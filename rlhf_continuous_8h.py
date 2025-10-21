#!/usr/bin/env python3
"""
RLHF Contínuo por 8 Horas
Executa pipeline RLHF em loop automático até completar 8 horas
"""
import subprocess
import time
from datetime import datetime, timedelta
from pathlib import Path
import sys

# Configurações
DURATION_HOURS = 8
MAX_ITERATIONS = 20  # Limite de segurança

def get_dataset_size():
    """Retorna número de samples no dataset"""
    samples_file = Path('data/samples.jsonl')
    if samples_file.exists():
        return len(samples_file.read_text(encoding='utf-8').strip().split('\n'))
    return 0

def write_log(message, log_file):
    """Escreve no log e no console"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{timestamp}] {message}"
    print(log_message)
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(log_message + '\n')

def show_progress(iteration, start_size, current_size, elapsed_hours, remaining_hours):
    """Mostra progresso do treinamento"""
    growth = current_size - start_size
    growth_pct = (growth / start_size * 100) if start_size > 0 else 0
    
    print("\n" + "="*60)
    print("PROGRESSO DO TREINAMENTO CONTÍNUO")
    print("="*60)
    print(f"\nIteração: {iteration}")
    print(f"Dataset inicial: {start_size} samples")
    print(f"Dataset atual: {current_size} samples")
    print(f"Crescimento: +{growth} samples (+{growth_pct:.1f}%)")
    print(f"\nTempo decorrido: {elapsed_hours:.1f}h")
    print(f"Tempo restante: ~{remaining_hours:.1f}h\n")

def run_command(cmd, log_file, step_name):
    """Executa comando e loga output"""
    write_log(f"  Executando: {step_name}", log_file)
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace'
        )
        
        # Log output
        if result.stdout:
            for line in result.stdout.split('\n'):
                if line.strip():
                    write_log(f"    {line}", log_file)
        
        if result.returncode != 0:
            write_log(f"  ⚠️  AVISO: {step_name} terminou com código {result.returncode}", log_file)
            if result.stderr:
                write_log(f"  Erro: {result.stderr[:200]}", log_file)
            return False
        
        write_log(f"  ✅ {step_name} concluído", log_file)
        return True
        
    except Exception as e:
        write_log(f"  ❌ ERRO em {step_name}: {e}", log_file)
        return False

def main():
    # Setup
    start_time = datetime.now()
    end_time = start_time + timedelta(hours=DURATION_HOURS)
    log_file = f"rlhf_continuous_{start_time.strftime('%Y%m%d_%H%M%S')}.log"
    
    print("="*60)
    print("TREINAMENTO RLHF CONTÍNUO - 8 HORAS")
    print("="*60)
    print(f"\nInício: {start_time.strftime('%H:%M:%S')}")
    print(f"Término previsto: {end_time.strftime('%H:%M:%S')}")
    print(f"Duração: {DURATION_HOURS} horas")
    print(f"Log: {log_file}\n")
    
    write_log("=== INÍCIO DO TREINAMENTO CONTÍNUO ===", log_file)
    write_log(f"Duração: {DURATION_HOURS} horas", log_file)
    write_log(f"Término em: {end_time.strftime('%Y-%m-%d %H:%M:%S')}", log_file)
    
    initial_size = get_dataset_size()
    write_log(f"Dataset inicial: {initial_size} samples", log_file)
    
    iteration = 0
    
    # Loop principal
    while datetime.now() < end_time and iteration < MAX_ITERATIONS:
        iteration += 1
        current_time = datetime.now()
        elapsed = (current_time - start_time).total_seconds() / 3600
        remaining = (end_time - current_time).total_seconds() / 3600
        
        write_log("", log_file)
        write_log(f"=== ITERAÇÃO {iteration} ===", log_file)
        write_log(f"Hora: {current_time.strftime('%H:%M:%S')}", log_file)
        
        current_size = get_dataset_size()
        show_progress(iteration, initial_size, current_size, elapsed, remaining)
        
        print("Executando pipeline RLHF...\n")
        
        # Passo 1: Build Telemetry
        print("Passo 1/4: Build Telemetry...")
        write_log("[1/4] Build Telemetry", log_file)
        run_command("python training/reward/build_telemetry.py", log_file, "Build Telemetry")
        
        # Passo 2: Train Reward
        print("\nPasso 2/4: Train Reward Model...")
        write_log("[2/4] Train Reward Model", log_file)
        run_command("python training/reward/train_reward.py", log_file, "Train Reward")
        
        # Passo 3: PPO RLHF
        print("\nPasso 3/4: PPO RLHF...")
        write_log("[3/4] PPO RLHF", log_file)
        run_command("python training/reward/ppo_rlhf.py", log_file, "PPO RLHF")
        
        # Passo 4: Re-treinar modelo
        print("\nPasso 4/4: Re-treinando modelo...")
        write_log("[4/4] Re-treinar modelo", log_file)
        run_command("python training/sft_lora.py", log_file, "SFT Re-treino")
        
        # Verificar crescimento
        new_size = get_dataset_size()
        growth = new_size - current_size
        
        write_log(f"Dataset: {current_size} -> {new_size} samples (+{growth})", log_file)
        
        if growth == 0:
            write_log("⚠️  AVISO: Dataset não cresceu nesta iteração", log_file)
            print("⚠️  AVISO: Dataset não cresceu, modelo pode estar saturado\n")
        else:
            print(f"✅ Dataset cresceu: +{growth} samples\n")
        
        write_log(f"Iteração {iteration} concluída", log_file)
        
        # Verificar tempo restante
        time_left_minutes = (end_time - datetime.now()).total_seconds() / 60
        if time_left_minutes < 60:
            write_log("Menos de 1 hora restante, encerrando", log_file)
            print("⏱️  Tempo insuficiente para nova iteração (< 1h restante)")
            break
        
        print("Aguardando 30 segundos antes da próxima iteração...")
        time.sleep(30)
    
    # Relatório final
    final_size = get_dataset_size()
    total_growth = final_size - initial_size
    total_time = (datetime.now() - start_time).total_seconds() / 3600
    samples_per_hour = total_growth / total_time if total_time > 0 else 0
    growth_pct = (total_growth / initial_size * 100) if initial_size > 0 else 0
    
    print("\n" + "="*60)
    print("TREINAMENTO CONTÍNUO CONCLUÍDO!")
    print("="*60)
    print("\nEstatísticas Finais:")
    print(f"  • Iterações completadas: {iteration}")
    print(f"  • Dataset inicial: {initial_size} samples")
    print(f"  • Dataset final: {final_size} samples")
    print(f"  • Crescimento total: +{total_growth} samples (+{growth_pct:.1f}%)")
    print(f"  • Tempo total: {total_time:.2f}h")
    print(f"  • Samples/hora: {samples_per_hour:.1f}")
    print(f"\nLog completo: {log_file}")
    print("\nModelo treinado disponível em: out/sft/model/\n")
    
    write_log("", log_file)
    write_log("=== TREINAMENTO CONCLUÍDO ===", log_file)
    write_log(f"Iterações: {iteration}", log_file)
    write_log(f"Dataset: {initial_size} -> {final_size} (+{total_growth})", log_file)
    write_log(f"Tempo: {total_time:.2f}h", log_file)
    write_log(f"Taxa: {samples_per_hour:.1f} samples/hora", log_file)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Treinamento interrompido pelo usuário")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ ERRO FATAL: {e}")
        sys.exit(1)
