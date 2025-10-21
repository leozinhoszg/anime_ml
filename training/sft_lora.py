import json, os
from datasets import Dataset
from transformers import AutoTokenizer, AutoModelForCausalLM, TrainingArguments, Trainer, DataCollatorForLanguageModeling, TrainerCallback
from peft import LoraConfig, get_peft_model
import torch

BASE_MODEL = os.getenv("BASE_MODEL", "bigcode/starcoder2-7b")

# ==== GPU MONITORING ====
def get_gpu_stats():
    """Retorna estatísticas da GPU"""
    if not torch.cuda.is_available():
        return {}
    stats = {
        'memory_allocated_gb': torch.cuda.memory_allocated(0) / 1024**3,
        'memory_reserved_gb': torch.cuda.memory_reserved(0) / 1024**3,
    }
    try:
        import pynvml
        pynvml.nvmlInit()
        handle = pynvml.nvmlDeviceGetHandleByIndex(0)
        util = pynvml.nvmlDeviceGetUtilizationRates(handle)
        stats['gpu_util_percent'] = util.gpu
        temp = pynvml.nvmlDeviceGetTemperature(handle, pynvml.NVML_TEMPERATURE_GPU)
        stats['temperature_c'] = temp
        power = pynvml.nvmlDeviceGetPowerUsage(handle) / 1000.0
        stats['power_w'] = power
        pynvml.nvmlShutdown()
    except:
        pass
    return stats

def print_gpu_stats(prefix=""):
    """Imprime stats da GPU"""
    stats = get_gpu_stats()
    if not stats:
        return
    print(f"{prefix}📊 GPU: {stats.get('memory_allocated_gb', 0):.2f}GB alocados | "
          f"{stats.get('memory_reserved_gb', 0):.2f}GB reservados", end="")
    if 'gpu_util_percent' in stats:
        print(f" | Util: {stats['gpu_util_percent']:.0f}%", end="")
    if 'temperature_c' in stats:
        print(f" | {stats['temperature_c']}°C", end="")
    if 'power_w' in stats:
        print(f" | {stats['power_w']:.0f}W", end="")
    print()

class GPUMonitorCallback(TrainerCallback):
    """Callback para monitorar GPU durante treino"""
    def __init__(self, log_interval=10):
        super().__init__()
        self.log_interval = log_interval
        self.step_count = 0
    
    def on_step_end(self, args, state, control, **kwargs):
        self.step_count += 1
        if self.step_count % self.log_interval == 0:
            print_gpu_stats(f"\n[Step {self.step_count}] ")
        return control

def read_jsonl(path):
    for line in open(path, 'r', encoding='utf-8'):
        yield json.loads(line)

def build_rows(jsonl_path):
    rows = []
    import sys
    from pathlib import Path
    # Adiciona o diretório raiz ao path
    root_dir = Path(__file__).parent.parent
    if str(root_dir) not in sys.path:
        sys.path.insert(0, str(root_dir))
    
    from training.templates.format_sample import format_input
    for row in read_jsonl(jsonl_path):
        x = format_input(json.dumps(row['intent_json'], ensure_ascii=False), row['target'])
        y = row['code']
        rows.append({"input_text": x, "labels": y})
    return rows

def preprocess(example, tok, max_len=4096):
    text = example['input_text'] + "\n\n[RESPOSTA]\n" + example['labels']
    toks = tok(text, truncation=True, max_length=max_len)
    toks['labels'] = toks['input_ids'].copy()
    return toks

def main():
    import sys
    from pathlib import Path
    
    # Garantir que estamos no diretório raiz do projeto
    root_dir = Path(__file__).parent.parent
    os.chdir(root_dir)
    
    print(f"Diretorio de trabalho: {os.getcwd()}")
    print(f"Carregando modelo base: {BASE_MODEL}")
    
    tok = AutoTokenizer.from_pretrained(BASE_MODEL, use_fast=True)
    
    # Configura pad_token se não existir
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
        print(f"Configurado pad_token = eos_token ({tok.eos_token})")
    
    # Carrega modelo com otimizações de memória
    import torch
    from transformers import BitsAndBytesConfig
    
    print("Carregando modelo com quantizacao 4-bit (QLoRA)...")
    
    # Configuração de quantização 4-bit (QLoRA - mais eficiente e estável)
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_use_double_quant=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.bfloat16,
    )
    
    model = AutoModelForCausalLM.from_pretrained(
        BASE_MODEL,
        quantization_config=bnb_config,
        device_map="auto",
        trust_remote_code=True,
    )
    
    # Prepara modelo para treino com quantização
    from peft import prepare_model_for_kbit_training
    model = prepare_model_for_kbit_training(model)
    
    print("Modelo carregado em 4-bit (QLoRA)")

    lora = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05, target_modules=["q_proj","v_proj","k_proj","o_proj"])
    model = get_peft_model(model, lora)
    
    print("Carregando samples...")
    rows = build_rows('data/samples.jsonl')
    print(f"Total de samples: {len(rows)}")
    
    ds = Dataset.from_list(rows).shuffle(seed=42)
    tokenized = ds.map(lambda e: preprocess(e, tok), remove_columns=ds.column_names)

    # Detecta se há GPU disponível
    import torch
    has_cuda = torch.cuda.is_available()
    print(f"GPU disponivel: {has_cuda}")
    if has_cuda:
        print(f"GPU: {torch.cuda.get_device_name(0)}")
    else:
        print("Treinamento em CPU (mais lento)")

    args = TrainingArguments(
        output_dir='out/sft',
        per_device_train_batch_size=1,
        gradient_accumulation_steps=4,  # Reduzido para economizar memória
        learning_rate=2e-4,
        num_train_epochs=3,
        logging_steps=1,
        save_steps=500,
        save_total_limit=2,
        fp16=has_cuda,  # Já está usando com torch.float16
        dataloader_pin_memory=False,  # Desabilita para economizar memória
        gradient_checkpointing=True,  # Habilita gradient checkpointing
        optim="adamw_torch",  # Otimizador mais eficiente
        max_grad_norm=1.0,
    )

    coll = DataCollatorForLanguageModeling(tok, mlm=False)
    
    # Adiciona callback de monitoramento GPU
    gpu_callback = GPUMonitorCallback(log_interval=10)
    
    trainer = Trainer(
        model=model, 
        args=args, 
        train_dataset=tokenized, 
        data_collator=coll,
        callbacks=[gpu_callback]
    )
    
    # Limpa cache da GPU antes de começar
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
        print("\n" + "="*60)
        print_gpu_stats("💾 GPU Antes do Treino: ")
        print("="*60)
    
    print("\n" + "="*60)
    print("Iniciando treino...")
    print("="*60)
    trainer.train()
    
    print("\n" + "="*60)
    print("Salvando modelo...")
    print("="*60)
    model.save_pretrained('out/sft/model')
    tok.save_pretrained('out/sft/model')
    
    print("\n" + "="*60)
    print("TREINO CONCLUIDO COM SUCESSO!")
    print("="*60)
    if torch.cuda.is_available():
        print_gpu_stats("💾 GPU Final: ")
    print(f"Modelo salvo em: out/sft/model/")
    print(f"Total de samples treinados: {len(rows)}")
    print("\nProximos passos:")
    print("1. Testar geracao: python generator/cli.py --intent example_intent.json --out test.tsx")
    print("2. Iniciar API: uvicorn generator.api:app --reload")
    print("3. Avaliar: node eval/runner.mjs")

if __name__ == '__main__':
    main()
