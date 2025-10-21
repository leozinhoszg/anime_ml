"""
Seleciona os melhores intents para RLHF rápido
"""
from pathlib import Path
import shutil

def select_best_intents():
    """Move intents menos importantes para backup temporário"""
    
    intents_dir = Path('c:/Users/Lguimaraes/Downloads/Machine_Learning/intents')
    backup_dir = Path('c:/Users/Lguimaraes/Downloads/Machine_Learning/intents_temp_backup')
    backup_dir.mkdir(exist_ok=True)
    
    # Intents ESSENCIAIS (manter estes)
    essential = [
        'fade_intent.json',
        'slide_intent.json',
        'stagger_intent.json',
        'hover_intent.json',
        'bounce_intent.json',
        'modal_intent.json',
        'scroll_intent.json',
        'loading_intent.json',
        'example_intent.json',
        'fade_slide_up_intent.json',
        'fade_slide_down_intent.json',
        'hover_lift_intent.json',
        'stagger_grid_intent.json'
    ]
    
    print("="*60)
    print("Selecionando Melhores Intents para RLHF Rápido")
    print("="*60)
    print()
    
    moved = 0
    kept = 0
    
    for file in intents_dir.glob('*.json'):
        if file.name in essential:
            kept += 1
            print(f"✅ MANTER: {file.name}")
        else:
            shutil.move(str(file), str(backup_dir / file.name))
            moved += 1
            print(f"📦 BACKUP: {file.name}")
    
    print()
    print("="*60)
    print(f"✅ Seleção Concluída!")
    print("="*60)
    print()
    print(f"📊 Estatísticas:")
    print(f"   • Mantidos: {kept} intents")
    print(f"   • Em backup: {moved} intents")
    print(f"   • Backup em: {backup_dir}")
    print()
    print(f"⏱️  Tempo estimado:")
    print(f"   • Antes: 50-60 minutos (34 intents)")
    print(f"   • Agora: 20-25 minutos ({kept} intents)")
    print(f"   • Economia: ~30-35 minutos!")
    print()
    print("🔄 Para restaurar todos:")
    print(f"   mv {backup_dir}/* {intents_dir}/")
    print()
    print("🚀 Execute RLHF:")
    print("   .\\rlhf_pipeline.ps1")
    print()

if __name__ == "__main__":
    select_best_intents()
