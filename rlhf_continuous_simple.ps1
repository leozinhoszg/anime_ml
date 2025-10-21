# RLHF Contínuo - Versão Simplificada (sem Tee-Object)
# Executa pipeline RLHF em loop por 8 horas

param(
    [int]$DurationHours = 8
)

$startTime = Get-Date
$endTime = $startTime.AddHours($DurationHours)
$iteration = 0

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "TREINAMENTO RLHF CONTINUO - $DurationHours HORAS" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Inicio: $(Get-Date -Format 'HH:mm:ss')" -ForegroundColor Yellow
Write-Host "Termino previsto: $($endTime.ToString('HH:mm:ss'))" -ForegroundColor Yellow
Write-Host ""

$initialSize = 0
if (Test-Path "data/samples.jsonl") {
    $initialSize = (Get-Content "data/samples.jsonl" | Measure-Object -Line).Lines
}
Write-Host "Dataset inicial: $initialSize samples" -ForegroundColor Gray
Write-Host ""

while ((Get-Date) -lt $endTime -and $iteration -lt 20) {
    $iteration++
    $currentTime = Get-Date
    $elapsed = [math]::Round((($currentTime - $startTime).TotalHours), 1)
    $remaining = [math]::Round((($endTime - $currentTime).TotalHours), 1)
    
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host "ITERACAO $iteration - $(Get-Date -Format 'HH:mm:ss')" -ForegroundColor Yellow
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host "Tempo: ${elapsed}h / ${DurationHours}h (${remaining}h restante)" -ForegroundColor Gray
    Write-Host ""
    
    # Build Telemetry
    Write-Host "[1/4] Build Telemetry..." -ForegroundColor Cyan
    python training/reward/build_telemetry.py
    Write-Host ""
    
    # Train Reward
    Write-Host "[2/4] Train Reward Model..." -ForegroundColor Cyan
    python training/reward/train_reward.py
    Write-Host ""
    
    # PPO RLHF
    Write-Host "[3/4] PPO RLHF..." -ForegroundColor Cyan
    python training/reward/ppo_rlhf.py
    Write-Host ""
    
    # Re-treinar
    Write-Host "[4/4] Re-treinando modelo..." -ForegroundColor Cyan
    python training/sft_lora.py
    Write-Host ""
    
    # Verificar crescimento
    $currentSize = 0
    if (Test-Path "data/samples.jsonl") {
        $currentSize = (Get-Content "data/samples.jsonl" | Measure-Object -Line).Lines
    }
    $growth = $currentSize - $initialSize
    
    Write-Host "Dataset: $initialSize -> $currentSize samples (+$growth)" -ForegroundColor Green
    Write-Host ""
    
    # Verificar tempo
    $timeLeft = ($endTime - (Get-Date)).TotalMinutes
    if ($timeLeft -lt 60) {
        Write-Host "Tempo insuficiente para nova iteracao (< 1h)" -ForegroundColor Yellow
        break
    }
    
    Write-Host "Aguardando 30 segundos..." -ForegroundColor Gray
    Start-Sleep -Seconds 30
    Write-Host ""
}

# Relatório final
$finalSize = 0
if (Test-Path "data/samples.jsonl") {
    $finalSize = (Get-Content "data/samples.jsonl" | Measure-Object -Line).Lines
}
$totalGrowth = $finalSize - $initialSize
$totalTime = [math]::Round((((Get-Date) - $startTime).TotalHours), 2)

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "TREINAMENTO CONCLUIDO!" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Iteracoes: $iteration" -ForegroundColor White
Write-Host "Dataset: $initialSize -> $finalSize (+$totalGrowth)" -ForegroundColor Green
Write-Host "Tempo: ${totalTime}h" -ForegroundColor White
Write-Host "Taxa: $([math]::Round($totalGrowth / $totalTime, 1)) samples/hora" -ForegroundColor Cyan
Write-Host ""
Write-Host "Modelo em: out/sft/model/" -ForegroundColor Green
Write-Host ""
