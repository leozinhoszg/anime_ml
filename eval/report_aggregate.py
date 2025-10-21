"""
Agrega métricas de múltiplas execuções e gera relatório consolidado.
"""
import json
from pathlib import Path
import statistics

def aggregate_reports(eval_dir='out/eval'):
    metrics_files = list(Path(eval_dir).rglob('metrics.json'))
    if not metrics_files:
        print("Nenhum arquivo metrics.json encontrado")
        return
    
    all_fps = []
    all_std = []
    
    for f in metrics_files:
        data = json.load(open(f))
        all_fps.append(data.get('fps', 0))
        all_std.append(data.get('frame_std_ms', 0))
    
    print(f"\n=== Relatório Agregado ({len(metrics_files)} amostras) ===")
    print(f"FPS médio: {statistics.mean(all_fps):.2f}")
    print(f"FPS mediano: {statistics.median(all_fps):.2f}")
    print(f"Frame std médio: {statistics.mean(all_std):.2f}ms")
    print(f"Frame std mediano: {statistics.median(all_std):.2f}ms")

if __name__ == '__main__':
    aggregate_reports()
