"""
Organiza intents em subpasta e atualiza todo o sistema RLHF para v4
"""
import shutil
from pathlib import Path

def organize_intents():
    print("="*60)
    print("Organizando Intents e Atualizando RLHF v4")
    print("="*60)
    print()
    
    # 1. Criar pasta intents
    print("1️⃣  Criando pasta intents/...")
    intents_dir = Path("intents")
    intents_dir.mkdir(exist_ok=True)
    print(f"   ✅ {intents_dir} criado")
    
    # 2. Mover todos os *_intent.json
    print("\n2️⃣  Movendo arquivos *_intent.json...")
    intent_files = list(Path('.').glob('*_intent.json'))
    
    if not intent_files:
        print("   ⚠️  Nenhum arquivo *_intent.json encontrado na raiz")
    else:
        for f in intent_files:
            dest = intents_dir / f.name
            shutil.move(str(f), str(dest))
            print(f"   ✅ {f.name} → intents/{f.name}")
        
        print(f"\n   📊 Total movido: {len(intent_files)} arquivos")
    
    # 3. Remover config_v4.json (não essencial)
    print("\n3️⃣  Limpando arquivos desnecessários...")
    config_v4 = Path("config_v4.json")
    if config_v4.exists():
        config_v4.unlink()
        print(f"   ✅ {config_v4} removido")
    else:
        print(f"   ℹ️  {config_v4} não encontrado")
    
    print("\n" + "="*60)
    print("✅ Organização Concluída!")
    print("="*60)
    print()
    print(f"📂 Intents agora em: intents/")
    print(f"📋 Total: {len(intent_files)} arquivos")
    print()
    print("🎯 Próximo: Atualizar sistema RLHF para usar nova pasta e API v4")
    print()

if __name__ == "__main__":
    organize_intents()
