# RLHF Contínuo por 8 Horas
# Executa pipeline RLHF em loop até completar 8 horas

param(
    [int]$DurationHours = 8,
    [int]$MaxIterations = 20  # Máximo de iterações (segurança)
)

$ErrorActionPreference = "Continue"

# Configurações
$startTime = Get-Date
$endTime = $startTime.AddHours($DurationHours)
$iteration = 0
$logFile = "rlhf_continuous_$(Get-Date -Format 'yyyyMMdd_HHmmss').log"

function Write-Log {
    param($Message)
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $logMessage = "[$timestamp] $Message"
    Write-Host $logMessage
    Add-Content -Path $logFile -Value $logMessage
}

function Get-DatasetSize {
    if (Test-Path "data/samples.jsonl") {
        return (Get-Content "data/samples.jsonl" | Measure-Object -Line).Lines
    }
    return 0
}

function Show-Progress {
    param($Iteration, $StartSize, $CurrentSize, $ElapsedHours, $RemainingHours)
    
    Write-Host ""
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host "PROGRESSO DO TREINAMENTO CONTÍNUO" -ForegroundColor Cyan
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Iteração: $Iteration" -ForegroundColor Yellow
    Write-Host "Dataset inicial: $StartSize samples" -ForegroundColor Gray
    Write-Host "Dataset atual: $CurrentSize samples" -ForegroundColor Green
    Write-Host "Crescimento: +$($CurrentSize - $StartSize) samples (+$([math]::Round((($CurrentSize - $StartSize) / $StartSize) * 100, 1))%)" -ForegroundColor Green
    Write-Host ""
    Write-Host "Tempo decorrido: $([math]::Round($ElapsedHours, 1))h" -ForegroundColor Gray
    Write-Host "Tempo restante: ~$([math]::Round($RemainingHours, 1))h" -ForegroundColor Gray
    Write-Host ""
}

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "TREINAMENTO RLHF CONTÍNUO - 8 HORAS" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Início: $(Get-Date -Format 'HH:mm:ss')" -ForegroundColor Yellow
Write-Host "Término previsto: $($endTime.ToString('HH:mm:ss'))" -ForegroundColor Yellow
Write-Host "Duração: $DurationHours horas" -ForegroundColor Yellow
Write-Host "Log: $logFile" -ForegroundColor Gray
Write-Host ""

Write-Log "=== INÍCIO DO TREINAMENTO CONTÍNUO ==="
Write-Log "Duração: $DurationHours horas"
Write-Log "Término em: $($endTime.ToString('yyyy-MM-dd HH:mm:ss'))"

$initialSize = Get-DatasetSize
Write-Log "Dataset inicial: $initialSize samples"

# Loop principal
while ((Get-Date) -lt $endTime -and $iteration -lt $MaxIterations) {
    $iteration++
    $currentTime = Get-Date
    $elapsed = ($currentTime - $startTime).TotalHours
    $remaining = ($endTime - $currentTime).TotalHours
    
    Write-Log ""
    Write-Log "=== ITERAÇÃO $iteration ==="
    Write-Log "Hora: $($currentTime.ToString('HH:mm:ss'))"
    
    $currentSize = Get-DatasetSize
    Show-Progress -Iteration $iteration -StartSize $initialSize -CurrentSize $currentSize -ElapsedHours $elapsed -RemainingHours $remaining
    
    # Executar pipeline RLHF
    Write-Host "Executando pipeline RLHF..." -ForegroundColor Yellow
    Write-Log "Iniciando pipeline RLHF (iteração $iteration)"
    
    try {
        # Passo 1: Build Telemetry
        Write-Host ""
        Write-Host "Passo 1/4: Build Telemetry..." -ForegroundColor Cyan
        Write-Log "  [1/4] Build Telemetry"
        
        $output = python training/reward/build_telemetry.py 2>&1
        $output | Out-File -FilePath $logFile -Append -Encoding UTF8
        Write-Host $output
        
        if ($LASTEXITCODE -ne 0) {
            Write-Log "  ERRO no Build Telemetry (exit code: $LASTEXITCODE)"
            Write-Host "AVISO: Erro no Build Telemetry, continuando..." -ForegroundColor Yellow
        }
        
        # Passo 2: Train Reward
        Write-Host ""
        Write-Host "Passo 2/4: Train Reward Model..." -ForegroundColor Cyan
        Write-Log "  [2/4] Train Reward Model"
        
        $output = python training/reward/train_reward.py 2>&1
        $output | Out-File -FilePath $logFile -Append -Encoding UTF8
        Write-Host $output
        
        if ($LASTEXITCODE -ne 0) {
            Write-Log "  ERRO no Train Reward (exit code: $LASTEXITCODE)"
            Write-Host "AVISO: Erro no Train Reward, continuando..." -ForegroundColor Yellow
        }
        
        # Passo 3: PPO RLHF
        Write-Host ""
        Write-Host "Passo 3/4: PPO RLHF..." -ForegroundColor Cyan
        Write-Log "  [3/4] PPO RLHF"
        
        $output = python training/reward/ppo_rlhf.py 2>&1
        $output | Out-File -FilePath $logFile -Append -Encoding UTF8
        Write-Host $output
        
        if ($LASTEXITCODE -ne 0) {
            Write-Log "  ERRO no PPO RLHF (exit code: $LASTEXITCODE)"
            Write-Host "AVISO: Erro no PPO RLHF, continuando..." -ForegroundColor Yellow
        }
        
        # Passo 4: Re-treinar modelo
        Write-Host ""
        Write-Host "Passo 4/4: Re-treinando modelo..." -ForegroundColor Cyan
        Write-Log "  [4/4] Re-treinar modelo"
        
        $output = python training/sft_lora.py 2>&1
        $output | Out-File -FilePath $logFile -Append -Encoding UTF8
        Write-Host $output
        
        if ($LASTEXITCODE -ne 0) {
            Write-Log "  ERRO no Re-treino (exit code: $LASTEXITCODE)"
            Write-Host "AVISO: Erro no Re-treino, continuando..." -ForegroundColor Yellow
        }
        
        # Verificar crescimento do dataset
        $newSize = Get-DatasetSize
        $growth = $newSize - $currentSize
        
        Write-Log "  Dataset: $currentSize -> $newSize samples (+$growth)"
        
        if ($growth -eq 0) {
            Write-Log "  AVISO: Dataset não cresceu nesta iteração"
            Write-Host "AVISO: Dataset não cresceu, modelo pode estar saturado" -ForegroundColor Yellow
        } else {
            Write-Host "Dataset cresceu: +$growth samples" -ForegroundColor Green
        }
        
        Write-Log "Iteração $iteration concluída com sucesso"
        
    } catch {
        Write-Log "  ERRO na iteração $iteration : $_"
        Write-Host "ERRO: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host "Continuando para próxima iteração..." -ForegroundColor Yellow
    }
    
    # Verificar se ainda há tempo
    $timeLeft = ($endTime - (Get-Date)).TotalMinutes
    if ($timeLeft -lt 60) {
        Write-Log "Menos de 1 hora restante, encerrando após esta iteração"
        Write-Host ""
        Write-Host "Tempo insuficiente para nova iteração (< 1h restante)" -ForegroundColor Yellow
        break
    }
    
    Write-Host ""
    Write-Host "Aguardando 30 segundos antes da próxima iteração..." -ForegroundColor Gray
    Start-Sleep -Seconds 30
}

# Relatório final
$finalSize = Get-DatasetSize
$totalGrowth = $finalSize - $initialSize
$totalTime = ((Get-Date) - $startTime).TotalHours

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "TREINAMENTO CONTÍNUO CONCLUÍDO!" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Estatísticas Finais:" -ForegroundColor Yellow
Write-Host "  • Iterações completadas: $iteration" -ForegroundColor White
Write-Host "  • Dataset inicial: $initialSize samples" -ForegroundColor White
Write-Host "  • Dataset final: $finalSize samples" -ForegroundColor Green
Write-Host "  • Crescimento total: +$totalGrowth samples (+$([math]::Round(($totalGrowth / $initialSize) * 100, 1))%)" -ForegroundColor Green
Write-Host "  • Tempo total: $([math]::Round($totalTime, 2))h" -ForegroundColor White
Write-Host "  • Samples/hora: $([math]::Round($totalGrowth / $totalTime, 1))" -ForegroundColor Cyan
Write-Host ""
Write-Host "Log completo: $logFile" -ForegroundColor Gray
Write-Host ""

Write-Log ""
Write-Log "=== TREINAMENTO CONCLUÍDO ==="
Write-Log "Iterações: $iteration"
Write-Log "Dataset: $initialSize -> $finalSize (+$totalGrowth)"
Write-Log "Tempo: $([math]::Round($totalTime, 2))h"
Write-Log "Taxa: $([math]::Round($totalGrowth / $totalTime, 1)) samples/hora"

Write-Host "Modelo treinado disponível em: out/sft/model/" -ForegroundColor Green
Write-Host ""
