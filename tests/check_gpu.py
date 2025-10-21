"""
Script para verificar configuração de GPU e PyTorch
"""
import torch
import sys

print("="*60)
print("Verificacao de GPU e PyTorch")
print("="*60)
print()

print(f"PyTorch version: {torch.__version__}")
print(f"Python version: {sys.version}")
print()

print(f"CUDA available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"CUDA version: {torch.version.cuda}")
    print(f"cuDNN version: {torch.backends.cudnn.version()}")
    print(f"GPU count: {torch.cuda.device_count()}")
    print(f"Current GPU: {torch.cuda.current_device()}")
    print(f"GPU name: {torch.cuda.get_device_name(0)}")
    print(f"GPU memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
else:
    print("CUDA version: N/A (PyTorch instalado sem suporte CUDA)")
    print()
    print("PROBLEMA DETECTADO:")
    print("PyTorch foi instalado SEM suporte a GPU!")
    print()
    print("SOLUCAO:")
    print("Reinstalar PyTorch com suporte CUDA:")
    print()
    print("# Desinstalar versao atual")
    print("pip uninstall torch torchvision torchaudio")
    print()
    print("# Instalar com CUDA 11.8")
    print("pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118")
    print()
    print("# OU com CUDA 12.1")
    print("pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121")
    print()
    print("Verifique sua versao CUDA com: nvidia-smi")
