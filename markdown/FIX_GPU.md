# 🎮 Como Habilitar GPU para Treino

## ✅ GPU Detectada!

Você tem uma **NVIDIA GeForce RTX 4060** com **CUDA 13.0** instalado!

O problema é que o PyTorch foi instalado sem suporte a GPU (versão CPU-only).

---

## 🚀 Solução Rápida (Script Automatizado)

### Opção 1: Use o Script PowerShell

```powershell
.\install_pytorch_gpu.ps1
```

Este script irá:
1. ✅ Desinstalar PyTorch atual (CPU-only)
2. ✅ Instalar PyTorch com suporte CUDA 12.1
3. ✅ Verificar se GPU foi detectada

**Tempo**: ~2-5 minutos

---

## 🔧 Solução Manual

### Passo 1: Ativar Ambiente Virtual
```powershell
.\.venv\Scripts\Activate.ps1
```

### Passo 2: Desinstalar PyTorch Atual
```powershell
pip uninstall -y torch torchvision torchaudio
```

### Passo 3: Instalar PyTorch com CUDA 12.1
```powershell
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

**Nota**: CUDA 12.1 é compatível com CUDA 13.0 (seu driver)

### Passo 4: Verificar Instalação
```powershell
python -c "import torch; print(f'CUDA: {torch.cuda.is_available()}'); print(f'GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else \"N/A\"}')"
```

**Resultado esperado:**
```
CUDA: True
GPU: NVIDIA GeForce RTX 4060
```

---

## 📊 Sua Configuração

```
GPU: NVIDIA GeForce RTX 4060
VRAM: 8 GB
CUDA: 13.0
Driver: 581.42
```

**Perfeito para treinar!** 🚀

---

## ⚡ Comparação de Performance

### Com CPU (atual)
- ❌ Treino: 2-3 **horas**
- ❌ Muito lento
- ❌ Uso intenso de RAM

### Com GPU (após correção)
- ✅ Treino: 5-10 **minutos**
- ✅ 15-20x mais rápido!
- ✅ Uso eficiente de VRAM

---

## 🎯 Após Instalar

### 1. Verificar GPU
```powershell
python check_gpu.py
```

### 2. Treinar com GPU
```powershell
python training\sft_lora.py
```

Você deve ver:
```
GPU disponivel: True
GPU: NVIDIA GeForce RTX 4060
```

### 3. Monitorar GPU Durante Treino
```powershell
# Em outro terminal
nvidia-smi -l 1
```

Você verá:
```
| NVIDIA GeForce RTX 4060    |   6000MiB / 8188MiB  |  95%  |
```

---

## 🐛 Troubleshooting

### Problema: CUDA out of memory
**Solução**: Seu modelo cabe na VRAM (8GB é suficiente)

Se der OOM:
```python
# Em training/sft_lora.py, reduza:
per_device_train_batch_size=1,
gradient_accumulation_steps=16,
```

### Problema: GPU ainda não detectada
1. Reinicie o terminal
2. Verifique se instalou do index correto:
   ```powershell
   pip list | findstr torch
   ```
   Deve mostrar: `torch==2.x.x+cu121`

3. Se mostrar apenas `torch==2.x.x` (sem +cu), reinstale:
   ```powershell
   pip uninstall torch torchvision torchaudio
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
   ```

---

## 📋 Checklist

Antes de treinar, verifique:

- [ ] PyTorch com CUDA instalado
- [ ] `check_gpu.py` mostra `CUDA: True`
- [ ] `nvidia-smi` mostra sua GPU
- [ ] Ambiente virtual ativado

---

## 🚀 Comando Final

Após instalar PyTorch com GPU:

```powershell
# 1. Verificar
python check_gpu.py

# 2. Treinar
python training\sft_lora.py

# 3. Monitorar (outro terminal)
nvidia-smi -l 1
```

**Tempo de treino estimado**: 5-10 minutos (vs 2-3 horas em CPU) 🚀

---

## 📊 Tamanhos de Download

- PyTorch CPU: ~150MB
- PyTorch CUDA: ~2.5GB

**Nota**: O download CUDA é maior, mas vale a pena pela velocidade!

---

**Execute agora**: `.\install_pytorch_gpu.ps1`

Ou manualmente:
```powershell
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```
