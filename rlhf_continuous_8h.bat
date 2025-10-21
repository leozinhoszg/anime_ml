@echo off
REM RLHF Continuo por 8 Horas - Versao Batch
REM Executa pipeline RLHF em loop automatico

setlocal enabledelayedexpansion
chcp 65001 > nul

echo ============================================================
echo TREINAMENTO RLHF CONTINUO - 8 HORAS
echo ============================================================
echo.
echo Inicio: %time%
echo.

set /a iteration=0
set /a max_iterations=20
set start_time=%time%

:loop
set /a iteration+=1

echo ============================================================
echo ITERACAO %iteration% - %time%
echo ============================================================
echo.

REM Build Telemetry
echo [1/4] Build Telemetry...
python training/reward/build_telemetry.py
if errorlevel 1 (
    echo AVISO: Erro no Build Telemetry
)
echo.

REM Train Reward
echo [2/4] Train Reward Model...
python training/reward/train_reward.py
if errorlevel 1 (
    echo AVISO: Erro no Train Reward
)
echo.

REM PPO RLHF
echo [3/4] PPO RLHF...
python training/reward/ppo_rlhf.py
if errorlevel 1 (
    echo AVISO: Erro no PPO RLHF
)
echo.

REM Re-treinar modelo
echo [4/4] Re-treinando modelo...
python training/sft_lora.py
if errorlevel 1 (
    echo AVISO: Erro no Re-treino
)
echo.

echo Iteracao %iteration% concluida
echo.

REM Verificar se deve continuar
if %iteration% geq %max_iterations% (
    echo Limite de iteracoes atingido: %max_iterations%
    goto :end
)

REM Aguardar 30 segundos
echo Aguardando 30 segundos...
timeout /t 30 /nobreak > nul
echo.

REM Continuar loop
goto :loop

:end
echo.
echo ============================================================
echo TREINAMENTO CONCLUIDO!
echo ============================================================
echo.
echo Iteracoes completadas: %iteration%
echo Termino: %time%
echo.
echo Modelo em: out/sft/model/
echo.
pause
