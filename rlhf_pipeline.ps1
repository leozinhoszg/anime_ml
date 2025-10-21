# Pipeline Completo de RLHF
# Executa todos os passos de melhoria contínua

Write-Host "================================================================" -ForegroundColor Cyan
Write-Host "Pipeline RLHF - Aprendizado Contínuo" -ForegroundColor Cyan
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host ""

# Passo 1: Coletar Telemetria
Write-Host "Passo 1/4: Coletando telemetria..." -ForegroundColor Yellow
python training/reward/build_telemetry.py
if ($LASTEXITCODE -ne 0) {
    Write-Host "Erro na coleta de telemetria!" -ForegroundColor Red
    exit 1
}

# Passo 2: Treinar Reward Model
Write-Host ""
Write-Host "Passo 2/4: Treinando Reward Model..." -ForegroundColor Yellow
python training/reward/train_reward.py
if ($LASTEXITCODE -ne 0) {
    Write-Host "Erro no treino do reward model!" -ForegroundColor Red
    exit 1
}

# Passo 3: Executar RLHF
Write-Host ""
Write-Host "Passo 3/4: Executando iteração RLHF..." -ForegroundColor Yellow
python training/reward/ppo_rlhf.py
if ($LASTEXITCODE -ne 0) {
    Write-Host "Erro no RLHF!" -ForegroundColor Red
    exit 1
}

# Passo 4: Re-treinar modelo com novos exemplos
Write-Host ""
Write-Host "Passo 4/4: Re-treinando modelo com novos exemplos..." -ForegroundColor Yellow
python training/sft_lora.py
if ($LASTEXITCODE -ne 0) {
    Write-Host "Erro no re-treino!" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "================================================================" -ForegroundColor Green
Write-Host "Pipeline RLHF Concluído com Sucesso!" -ForegroundColor Green
Write-Host "================================================================" -ForegroundColor Green
Write-Host ""
Write-Host "Modelo melhorado salvo em: out/sft/model/" -ForegroundColor Cyan
Write-Host "Execute novamente para continuar melhorando!" -ForegroundColor Cyan
