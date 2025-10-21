"""
Pipeline PPO/RLHF usando TRL.
Gera código → avalia com reward model → atualiza policy.
"""
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from pathlib import Path
import json
import sys

# Adiciona raiz ao path
root_dir = Path(__file__).parent.parent.parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))

# ==== GPU MONITORING ====
def print_gpu_stats(prefix=""):
    """Imprime stats da GPU"""
    if not torch.cuda.is_available():
        return
    mem_gb = torch.cuda.memory_allocated(0) / 1024**3
    reserved_gb = torch.cuda.memory_reserved(0) / 1024**3
    print(f"{prefix}📊 GPU: {mem_gb:.2f}GB alocados | {reserved_gb:.2f}GB reservados")

def load_reward_model(reward_path):
    """Carrega modelo de reward treinado"""
    from training.reward.train_reward import RewardModel
    from transformers import AutoTokenizer
    import torch
    
    print(f"Carregando reward model de: {reward_path}")
    
    tokenizer = AutoTokenizer.from_pretrained(reward_path)
    
    # Cria modelo (base ainda é microsoft/codebert-base)
    model = RewardModel(base='microsoft/codebert-base')
    
    # Carrega pesos treinados
    state_dict_path = Path(reward_path) / 'pytorch_model.bin'
    state_dict = torch.load(state_dict_path, map_location='cpu')
    model.load_state_dict(state_dict)
    model.eval()
    
    print("✅ Reward model carregado!")
    
    return model, tokenizer

def evaluate_with_reward(code, reward_model, reward_tokenizer):
    """Avalia código com reward model"""
    encoding = reward_tokenizer(
        code,
        max_length=512,
        padding='max_length',
        truncation=True,
        return_tensors='pt'
    )
    
    with torch.no_grad():
        output = reward_model(
            encoding['input_ids'],
            encoding['attention_mask']
        )
        
        # Se retornou dict, pega logits
        if isinstance(output, dict):
            score = output['logits']
        else:
            score = output
    
    # Converte para float
    if hasattr(score, 'item'):
        return score.item()
    else:
        return float(score)

def rlhf_iteration(policy_model, policy_tok, reward_model, reward_tok, intents, num_samples=5):
    """
    Uma iteração de RLHF:
    1. Gera código para cada intent
    2. Avalia com reward model
    3. Usa scores como recompensa
    4. Atualiza modelo (simplificado - sem PPO real)
    """
    print(f"\n{'='*60}")
    print("RLHF Iteration")
    print(f"{'='*60}\n")
    
    from generator.infer import build_prompt
    
    results = []
    
    for i, intent in enumerate(intents):
        print(f"Sample {i+1}/{len(intents)}")
        
        # Gera código
        prompt = build_prompt(intent, 'react_component')
        input_ids = policy_tok(prompt, return_tensors='pt')
        input_ids = {k: v.to(policy_model.device) for k, v in input_ids.items()}
        
        print(f"  Gerando código (max 400 tokens)...")
        
        with torch.no_grad():
            outputs = policy_model.generate(
                **input_ids,
                max_new_tokens=400,  # Reduzido de 800
                min_new_tokens=50,
                do_sample=True,
                top_p=0.92,
                temperature=0.6,
                num_beams=1,  # Greedy mais rápido
                early_stopping=True,
                pad_token_id=policy_tok.pad_token_id if policy_tok.pad_token_id else policy_tok.eos_token_id,
            )
        
        code = policy_tok.decode(outputs[0], skip_special_tokens=True)
        code = code.split('[RESPOSTA]')[-1].strip()
        
        # Avalia com reward
        reward_score = evaluate_with_reward(code, reward_model, reward_tok)
        
        print(f"  Reward: {reward_score:.3f}")
        
        results.append({
            'intent': intent,
            'code': code,
            'reward': reward_score,
        })
    
    avg_reward = sum(r['reward'] for r in results) / len(results)
    print(f"\nReward médio: {avg_reward:.3f}")
    
    # Filtra apenas bons exemplos (reward > 0.6)
    good_examples = [r for r in results if r['reward'] > 0.6]
    print(f"Bons exemplos: {len(good_examples)}/{len(results)}")
    
    return results, good_examples

def add_to_dataset(good_examples, dataset_file='data/samples.jsonl'):
    """Adiciona bons exemplos ao dataset"""
    print(f"\nAdicionando {len(good_examples)} exemplos ao dataset...")
    
    with open(dataset_file, 'a', encoding='utf-8') as f:
        for example in good_examples:
            sample = {
                'intent_json': example['intent'],
                'target': 'react_component',
                'code': example['code']
            }
            f.write(json.dumps(sample, ensure_ascii=False) + '\n')
    
    print(f"✅ Dataset atualizado!")

def main():
    print("="*60)
    print("PPO/RLHF Pipeline - Aprendizado Contínuo")
    print("="*60)
    
    model_path = 'out/sft/model'
    reward_path = 'out/reward/model'
    
    # Verifica se modelos existem
    if not Path(model_path).exists():
        print(f"❌ Modelo policy não encontrado: {model_path}")
        print("Execute primeiro: python training/sft_lora.py")
        return
    
    if not Path(reward_path).exists():
        print(f"❌ Modelo reward não encontrado: {reward_path}")
        print("Execute primeiro: python training/reward/train_reward.py")
        return
    
    # Carrega modelos
    print("\nCarregando policy model...")
    
    # Usa mesma config do treino (4-bit)
    from transformers import BitsAndBytesConfig
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_use_double_quant=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.bfloat16,
    )
    
    policy_tok = AutoTokenizer.from_pretrained(model_path)
    policy_model = AutoModelForCausalLM.from_pretrained(
        model_path,
        quantization_config=bnb_config,
        device_map="auto",
        trust_remote_code=True,
    )
    
    print("Carregando reward model...")
    reward_model, reward_tok = load_reward_model(reward_path)
    
    # Carrega intents (da pasta intents/ ou raiz)
    print("\nCarregando intents...")
    intents = []
    intents_dir = Path('intents')
    
    if intents_dir.exists():
        # Busca na pasta intents/
        for p in sorted(intents_dir.glob('*_intent.json')):
            intent = json.load(open(p, 'r', encoding='utf-8-sig'))
            intents.append(intent)
    else:
        # Fallback: busca na raiz
        if Path('example_intent.json').exists():
            intents.append(json.load(open('example_intent.json', 'r', encoding='utf-8-sig')))
        for p in Path('.').glob('*intent*.json'):
            intent = json.load(open(p, 'r', encoding='utf-8-sig'))
            if intent not in intents:
                intents.append(intent)
    
    if not intents:
        print("❌ Nenhum intent encontrado!")
        print("Crie arquivos *intent*.json para usar no RLHF")
        return
    
    print(f"Total de intents: {len(intents)}")
    
    if torch.cuda.is_available():
        print(f"🎮 GPU: {torch.cuda.get_device_name(0)}")
        torch.cuda.empty_cache()
        print_gpu_stats("Antes RLHF: ")
    
    # Executa iteração RLHF
    results, good_examples = rlhf_iteration(
        policy_model, policy_tok,
        reward_model, reward_tok,
        intents
    )
    
    if torch.cuda.is_available():
        print_gpu_stats("\nApós RLHF: ")
    
    # Adiciona bons exemplos ao dataset
    if good_examples:
        add_to_dataset(good_examples)
        
        print("\n" + "="*60)
        print("Re-treine o modelo para incorporar novos exemplos:")
        print("python training/sft_lora.py")
        print("="*60)
    else:
        print("\n⚠️  Nenhum exemplo com reward alto")
        print("Ajuste o modelo ou crie mais variações de intents")
    
    print("\n✅ Iteração RLHF concluída!")

if __name__ == '__main__':
    main()
