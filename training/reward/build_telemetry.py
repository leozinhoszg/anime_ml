"""
Coleta telemetria automática do código gerado.
Gera exemplos, testa no browser, extrai métricas (FPS, erros, etc).
"""
import json
import sys
import os
from pathlib import Path
import subprocess
import tempfile

# Adiciona raiz ao path
root_dir = Path(__file__).parent.parent.parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))

from generator.infer import generate_code
import torch

# ==== GPU MONITORING ====
def print_gpu_stats(prefix=""):
    """Imprime stats da GPU"""
    if not torch.cuda.is_available():
        return
    mem_gb = torch.cuda.memory_allocated(0) / 1024**3
    reserved_gb = torch.cuda.memory_reserved(0) / 1024**3
    print(f"{prefix}📊 GPU: {mem_gb:.2f}GB alocados | {reserved_gb:.2f}GB reservados")

def generate_and_evaluate(intent_json, target='react_component'):
    """
    Gera código a partir de intent e avalia performance
    
    Returns:
        dict com código, métricas e score
    """
    print(f"Gerando código para intent...")
    
    try:
        # Limpa cache GPU antes de gerar
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
            print_gpu_stats("  ")
        
        # Gera código
        code = generate_code(intent_json, target)
        
        # Análise básica do código
        has_errors = check_syntax_errors(code, target)
        code_quality = analyze_code_quality(code)
        
        # Tenta avaliar no browser (se Playwright instalado)
        try:
            browser_metrics = evaluate_in_browser(code, target)
        except:
            browser_metrics = {'fps': 0, 'frame_std': 0, 'duration': 0}
        
        # Calcula score (0-1)
        score = calculate_score(code_quality, browser_metrics, has_errors)
        
        return {
            'code': code,
            'intent_json': intent_json,
            'target': target,
            'has_errors': has_errors,
            'code_quality': code_quality,
            'browser_metrics': browser_metrics,
            'score': score,
        }
    except Exception as e:
        print(f"Erro ao gerar/avaliar: {e}")
        return {
            'code': '',
            'intent_json': intent_json,
            'target': target,
            'has_errors': True,
            'score': 0.0,
            'error': str(e)
        }

def check_syntax_errors(code, target):
    """Verifica erros de sintaxe no código"""
    # Checagens básicas
    if not code or len(code) < 50:
        return True
    
    if target == 'react_component':
        # React deve ter import, export, useEffect
        required = ['import', 'export', 'useEffect', 'anime']
        if not all(keyword in code for keyword in required):
            return True
    else:
        # HTML deve ter anime(
        if 'anime(' not in code:
            return True
    
    return False

def analyze_code_quality(code):
    """Analisa qualidade do código (0-1)"""
    score = 0.0
    
    # Tem imports?
    if 'import' in code:
        score += 0.2
    
    # Tem cleanup? (React)
    if 'return ()' in code or 'remove' in code:
        score += 0.2
    
    # Usa boas práticas?
    if 'useRef' in code:
        score += 0.15
    if 'useEffect' in code:
        score += 0.15
    
    # Tamanho razoável
    if 100 < len(code) < 2000:
        score += 0.15
    
    # Tem comentários ou estrutura clara
    if 'const' in code or 'let' in code:
        score += 0.15
    
    return min(score, 1.0)

def evaluate_in_browser(code, target):
    """
    Avalia código no browser usando Playwright (placeholder)
    Retorna métricas de performance
    """
    # TODO: Implementar avaliação real com Playwright
    # Por enquanto retorna estimativa baseada no código
    
    metrics = {
        'fps': 60,  # Assume 60fps
        'frame_std': 2.0,  # Baixa variação
        'duration': 0,
    }
    
    # Penaliza se tiver muitas operações
    if code.count('anime(') > 5:
        metrics['fps'] = 45
        metrics['frame_std'] = 5.0
    
    return metrics

def calculate_score(code_quality, browser_metrics, has_errors):
    """
    Calcula score final (0-1) combinando métricas
    
    Componentes:
    - 40% qualidade do código
    - 30% FPS (performance)
    - 20% consistência (frame_std)
    - 10% sem erros
    """
    if has_errors:
        return 0.1  # Penalidade grande por erros
    
    # Normaliza FPS (60 = 1.0, 30 = 0.5, 0 = 0.0)
    fps_score = min(browser_metrics.get('fps', 0) / 60.0, 1.0)
    
    # Normaliza frame_std (menor = melhor, 0 = 1.0, 10+ = 0.0)
    frame_std = browser_metrics.get('frame_std', 5.0)
    consistency_score = max(0, 1.0 - (frame_std / 10.0))
    
    # Combina scores
    final_score = (
        code_quality * 0.4 +
        fps_score * 0.3 +
        consistency_score * 0.2 +
        (0 if has_errors else 0.1)
    )
    
    return round(final_score, 3)

def collect_telemetry_from_intents(intent_files, output_file='out/telemetry.jsonl'):
    """
    Coleta telemetria gerando código para múltiplos intents
    """
    Path(output_file).parent.mkdir(parents=True, exist_ok=True)
    
    results = []
    for intent_file in intent_files:
        print(f"\nProcessando: {intent_file}")
        intent_json = json.load(open(intent_file, 'r', encoding='utf-8-sig'))  # utf-8-sig remove BOM automaticamente
        
        # Gera e avalia
        result = generate_and_evaluate(intent_json, target='react_component')
        results.append(result)
        
        print(f"  Score: {result['score']:.3f}")
        print(f"  Erros: {'Sim' if result['has_errors'] else 'Não'}")
    
    # Salva telemetria
    with open(output_file, 'w', encoding='utf-8') as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    
    print(f"\n✅ Telemetria salva em: {output_file}")
    print(f"Total de amostras: {len(results)}")
    print(f"Score médio: {sum(r['score'] for r in results) / len(results):.3f}")
    
    return results

def aggregate_telemetry(eval_dir='out/eval'):
    """Lê metrics.json de avaliações anteriores"""
    rows = []
    for p in Path(eval_dir).rglob('metrics.json'):
        try:
            data = json.load(open(p))
            rows.append({'sample_id': p.parent.name, **data})
        except:
            pass
    return rows

if __name__ == '__main__':
    print("="*60)
    print("Build Telemetry - Coleta de Métricas para RLHF")
    print("="*60)
    
    print("="*60)
    
    # Busca arquivos de intent (na pasta intents/ ou na raiz se não existir)
    intents_dir = Path('intents')
    intent_files = []
    
    if intents_dir.exists():
        # Busca na pasta intents/
        intent_files = sorted([str(p) for p in intents_dir.glob('*_intent.json')])
    else:
        # Fallback: busca na raiz (compatibilidade)
        if Path('example_intent.json').exists():
            intent_files.append('example_intent.json')
        for p in Path('.').glob('*intent*.json'):
            if str(p) not in intent_files:
                intent_files.append(str(p))
    
    if not intent_files:
        print("⚠️  Nenhum arquivo de intent encontrado!")
        print("Crie arquivos *intent*.json para gerar telemetria")
        sys.exit(1)
    
    print(f"\nEncontrados {len(intent_files)} arquivos de intent")
    print("Gerando código e coletando métricas...\n")
    
    if torch.cuda.is_available():
        print(f"🎮 GPU: {torch.cuda.get_device_name(0)}")
        print_gpu_stats("Inicial: ")
        print()
    
    # Coleta telemetria
    results = collect_telemetry_from_intents(intent_files)
    
    if torch.cuda.is_available():
        print_gpu_stats("\nFinal: ")
    
    print("\n" + "="*60)
    print("Próximo passo:")
    print("python training/reward/train_reward.py")
    print("="*60)
