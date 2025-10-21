# Script para reinstalar PyTorch com suporte GPU
# Para NVIDIA GeForce RTX 4060 com CUDA 13.0

Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host "Reinstalacao do PyTorch com Suporte GPU (CUDA)" -ForegroundColor Cyan
Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host ""

# Verifica se o ambiente virtual está ativado
if (-not $env:VIRTUAL_ENV) {
    Write-Host "Ativando ambiente virtual..." -ForegroundColor Yellow
    & .\.venv\Scripts\Activate.ps1
}

Write-Host "GPU Detectada: NVIDIA GeForce RTX 4060" -ForegroundColor Green
Write-Host "CUDA Version: 13.0" -ForegroundColor Green
Write-Host ""

Write-Host "Esta operacao ira:" -ForegroundColor Yellow
Write-Host "1. Desinstalar PyTorch atual (CPU-only)" -ForegroundColor Yellow
Write-Host "2. Instalar PyTorch com suporte CUDA 12.1" -ForegroundColor Yellow
Write-Host "3. Verificar instalacao" -ForegroundColor Yellow
Write-Host ""

$confirm = Read-Host "Continuar? (s/N)"
if ($confirm -ne "s" -and $confirm -ne "S") {
    Write-Host "Operacao cancelada." -ForegroundColor Red
    exit 0
}

Write-Host ""
Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host "Passo 1: Desinstalando PyTorch atual..." -ForegroundColor Yellow
Write-Host "=====================================================================" -ForegroundColor Cyan
pip uninstall -y torch torchvision torchaudio

Write-Host ""
Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host "Passo 2: Instalando PyTorch com CUDA 12.1..." -ForegroundColor Yellow
Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host "Isso pode levar alguns minutos..." -ForegroundColor Yellow
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

Write-Host ""
Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host "Passo 3: Verificando instalacao..." -ForegroundColor Yellow
Write-Host "=====================================================================" -ForegroundColor Cyan

python -c "import torch; print(f'PyTorch version: {torch.__version__}'); print(f'CUDA available: {torch.cuda.is_available()}'); print(f'CUDA version: {torch.version.cuda}'); print(f'GPU: {torch.cuda.get_device_name(0)}') if torch.cuda.is_available() else print('ERRO: GPU nao detectada')"

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "=====================================================================" -ForegroundColor Green
    Write-Host "SUCESSO! PyTorch com GPU instalado corretamente!" -ForegroundColor Green
    Write-Host "=====================================================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Agora voce pode treinar o modelo com GPU:" -ForegroundColor Cyan
    Write-Host "  python training\sft_lora.py" -ForegroundColor White
    Write-Host ""
} else {
    Write-Host ""
    Write-Host "=====================================================================" -ForegroundColor Red
    Write-Host "ERRO durante a instalacao!" -ForegroundColor Red
    Write-Host "=====================================================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "Tente instalar manualmente:" -ForegroundColor Yellow
    Write-Host "  pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121" -ForegroundColor White
    Write-Host ""
}
