# Setup Completo RLHF v4
# Organiza intents e garante que sistema funcione

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Setup RLHF v4 - Configuracao Completa" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Passo 1: Organizar intents
Write-Host "Passo 1/3: Organizando intents..." -ForegroundColor Yellow
& .\organize_intents.ps1

# Passo 2: Validar setup
Write-Host ""
Write-Host "Passo 2/3: Validando configuracao..." -ForegroundColor Yellow
python tools/validate_rlhf_v4.py
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "AVISO: Validacao encontrou problemas" -ForegroundColor Yellow
    Write-Host "Correja os problemas acima antes de continuar" -ForegroundColor Yellow
}

# Passo 3: Instrucoes finais
Write-Host ""
Write-Host "Passo 3/3: Proximo passos..." -ForegroundColor Yellow
Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Setup Concluido!" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "SISTEMA RLHF v4 PRONTO!" -ForegroundColor Green
Write-Host ""
Write-Host "Intents organizados em: intents/" -ForegroundColor Cyan
Write-Host "API configurada: v4 (animate, createTimeline)" -ForegroundColor Cyan
Write-Host ""
Write-Host "PROXIMOS PASSOS:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. Re-treinar modelo (OBRIGATORIO):" -ForegroundColor White
Write-Host "   python training/sft_lora.py" -ForegroundColor Gray
Write-Host "   Tempo: ~15-20 minutos" -ForegroundColor Gray
Write-Host ""
Write-Host "2. Executar pipeline RLHF:" -ForegroundColor White
Write-Host "   .\rlhf_pipeline.ps1" -ForegroundColor Gray
Write-Host "   Tempo: ~20-30 minutos" -ForegroundColor Gray
Write-Host ""
Write-Host "O que o RLHF v4 faz:" -ForegroundColor Yellow
Write-Host "  • Le intents de intents/" -ForegroundColor Gray
Write-Host "  • Gera codigo com API v4 (animate, createTimeline)" -ForegroundColor Gray
Write-Host "  • Avalia qualidade do codigo" -ForegroundColor Gray
Write-Host "  • Adiciona bons exemplos ao dataset" -ForegroundColor Gray
Write-Host "  • Re-treina modelo com novos exemplos" -ForegroundColor Gray
Write-Host ""
Write-Host "Dataset crescera automaticamente a cada execucao!" -ForegroundColor Green
Write-Host ""
