"""
Treina modelo de reward baseado em métricas (fps, frame_std) + feedback humano.
Arquitetura: encoder (code) → regressor → score [0,1]
"""
import torch
from transformers import AutoTokenizer, AutoModel, Trainer, TrainingArguments
from torch import nn
from torch.utils.data import Dataset
import json
from pathlib import Path

class RewardModel(nn.Module):
    def __init__(self, base='microsoft/codebert-base'):
        super().__init__()
        self.encoder = AutoModel.from_pretrained(base)
        self.head = nn.Linear(self.encoder.config.hidden_size, 1)
    
    def forward(self, input_ids, attention_mask, labels=None):
        h = self.encoder(input_ids, attention_mask).last_hidden_state[:, 0]
        logits = torch.sigmoid(self.head(h)).squeeze(-1)  # Remove última dimensão
        
        loss = None
        if labels is not None:
            # Garante mesma shape
            if logits.dim() == 0:  # scalar
                logits = logits.unsqueeze(0)
            if labels.dim() == 0:
                labels = labels.unsqueeze(0)
            # MSE Loss
            loss = nn.functional.mse_loss(logits, labels)
        
        return {'loss': loss, 'logits': logits} if loss is not None else logits

class TelemetryDataset(Dataset):
    def __init__(self, telemetry_file, tokenizer, max_length=512):
        self.data = []
        with open(telemetry_file, 'r', encoding='utf-8') as f:
            for line in f:
                self.data.append(json.loads(line))
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, idx):
        item = self.data[idx]
        code = item.get('code', '')
        score = item.get('score', 0.0)
        
        # Tokeniza código
        encoding = self.tokenizer(
            code,
            max_length=self.max_length,
            padding='max_length',
            truncation=True,
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].squeeze(),
            'attention_mask': encoding['attention_mask'].squeeze(),
            'labels': torch.tensor(score, dtype=torch.float32)
        }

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
        pynvml.nvmlShutdown()
    except:
        pass
    return stats

def print_gpu_stats(prefix=""):
    """Imprime stats da GPU"""
    stats = get_gpu_stats()
    if not stats:
        return
    print(f"{prefix}📊 GPU: {stats.get('memory_allocated_gb', 0):.2f}GB | "
          f"Util: {stats.get('gpu_util_percent', 0):.0f}% | "
          f"{stats.get('temperature_c', 0)}°C")

def compute_metrics(eval_pred):
    """Calcula métricas de avaliação"""
    import numpy as np
    
    # Predictions são os logits
    predictions = eval_pred.predictions
    labels = eval_pred.label_ids
    
    # Se predictions é tupla (loss, logits), pega apenas logits
    if isinstance(predictions, tuple):
        predictions = predictions[0]
    
    # Garante que são arrays numpy
    if not isinstance(predictions, np.ndarray):
        predictions = predictions.cpu().numpy() if hasattr(predictions, 'cpu') else np.array(predictions)
    if not isinstance(labels, np.ndarray):
        labels = labels.cpu().numpy() if hasattr(labels, 'cpu') else np.array(labels)
    
    # Flatten se necessário
    predictions = predictions.flatten()
    labels = labels.flatten()
    
    # Calcula métricas
    mse = float(np.mean((predictions - labels) ** 2))
    mae = float(np.mean(np.abs(predictions - labels)))
    
    return {
        'mse': mse,
        'mae': mae,
    }

def main():
    print("="*60)
    print("Train Reward Model - RLHF")
    print("="*60)
    
    telemetry_file = 'out/telemetry.jsonl'
    
    if not Path(telemetry_file).exists():
        print(f"❌ Arquivo {telemetry_file} não encontrado!")
        print("Execute primeiro: python training/reward/build_telemetry.py")
        return
    
    # Info GPU
    if torch.cuda.is_available():
        print(f"\n🎮 GPU: {torch.cuda.get_device_name(0)}")
        print_gpu_stats("Inicial: ")
    
    # Carrega tokenizer e modelo
    print("\nCarregando modelo base...")
    tokenizer = AutoTokenizer.from_pretrained('microsoft/codebert-base')
    model = RewardModel('microsoft/codebert-base')
    
    if torch.cuda.is_available():
        print_gpu_stats("Após carregar modelo: ")
    
    # Carrega dataset
    print("Carregando telemetria...")
    dataset = TelemetryDataset(telemetry_file, tokenizer)
    print(f"Total de amostras: {len(dataset)}")
    
    # Split train/val
    train_size = int(0.8 * len(dataset))
    val_size = len(dataset) - train_size
    
    if train_size < 1 or val_size < 1:
        print("⚠️  Dataset muito pequeno! Usando todos samples para treino.")
        train_dataset = dataset
        val_dataset = None
    else:
        train_dataset, val_dataset = torch.utils.data.random_split(
            dataset, [train_size, val_size]
        )
    
    # Configuração de treino
    training_args = TrainingArguments(
        output_dir='out/reward',
        num_train_epochs=10,
        per_device_train_batch_size=1,  # Reduzido pois temos poucos samples
        per_device_eval_batch_size=1,
        learning_rate=5e-5,
        logging_steps=1,
        eval_strategy='epoch' if val_dataset else 'no',
        save_strategy='epoch',
        save_total_limit=2,
        # Removido load_best_model_at_end pois temos poucos samples
    )
    
    # Treina
    print("\nIniciando treino...")
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
        print_gpu_stats("Antes do treino: ")
    
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset if val_dataset else None,
        compute_metrics=compute_metrics if val_dataset else None,
    )
    
    trainer.train()
    
    if torch.cuda.is_available():
        print_gpu_stats("\nApós treino: ")
    
    # Salva modelo final
    print("\nSalvando modelo...")
    output_dir = Path('out/reward/model')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Salva modelo customizado (PyTorch)
    torch.save(model.state_dict(), output_dir / 'pytorch_model.bin')
    
    # Salva config do encoder
    model.encoder.config.save_pretrained(output_dir)
    
    # Salva tokenizer
    tokenizer.save_pretrained(output_dir)
    
    print(f"Modelo salvo em: {output_dir}")
    
    print("\n" + "="*60)
    print("✅ Reward Model treinado com sucesso!")
    print("Modelo salvo em: out/reward/model/")
    print("\nPróximo passo:")
    print("python training/reward/ppo_rlhf.py")
    print("="*60)

if __name__ == '__main__':
    main()
