"""
Script de migração completa para AnimeJS v4
- Faz backup da configuração v3
- Substitui prompt do sistema
- Substitui dataset de treinamento
- Atualiza configurações
"""
import shutil
from pathlib import Path
from datetime import datetime

def migrate_to_v4():
    print("="*60)
    print("Migração para AnimeJS v4")
    print("="*60)
    print()
    
    # Cria diretório de backup
    backup_dir = Path(f"backups/v3_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
    backup_dir.mkdir(parents=True, exist_ok=True)
    print(f"📂 Backup será salvo em: {backup_dir}")
    print()
    
    # 1. Backup do prompt v3
    print("1️⃣  Fazendo backup do prompt v3...")
    prompt_v3 = Path("generator/prompt_runtime.txt")
    if prompt_v3.exists():
        shutil.copy(prompt_v3, backup_dir / "prompt_runtime_v3.txt")
        print(f"   ✅ Backup: {backup_dir / 'prompt_runtime_v3.txt'}")
    
    # 2. Backup do dataset v3
    print("\n2️⃣  Fazendo backup do dataset v3...")
    samples_v3 = Path("data/samples.jsonl")
    if samples_v3.exists():
        shutil.copy(samples_v3, backup_dir / "samples_v3.jsonl")
        samples_count = len(samples_v3.read_text(encoding='utf-8').strip().split('\n'))
        print(f"   ✅ Backup: {backup_dir / 'samples_v3.jsonl'} ({samples_count} samples)")
    
    # 3. Substituir prompt por v4
    print("\n3️⃣  Atualizando prompt do sistema para v4...")
    prompt_v4 = Path("generator/prompt_v4.txt")
    if prompt_v4.exists():
        shutil.copy(prompt_v4, prompt_v3)
        print(f"   ✅ {prompt_v3} atualizado com API v4")
    else:
        print(f"   ❌ {prompt_v4} não encontrado!")
        return False
    
    # 4. Substituir dataset por v4
    print("\n4️⃣  Atualizando dataset de treinamento para v4...")
    samples_v4 = Path("data/samples_v4.jsonl")
    if samples_v4.exists():
        shutil.copy(samples_v4, samples_v3)
        samples_count = len(samples_v3.read_text(encoding='utf-8').strip().split('\n'))
        print(f"   ✅ {samples_v3} atualizado com {samples_count} samples v4")
    else:
        print(f"   ❌ {samples_v4} não encontrado!")
        return False
    
    # 5. Criar arquivo de configuração v4
    print("\n5️⃣  Criando arquivo de configuração v4...")
    config_v4 = Path("config_v4.json")
    import json
    config = {
        "api_version": "v4",
        "migration_date": datetime.now().isoformat(),
        "backup_location": str(backup_dir),
        "changes": [
            "API: anime() → animate()",
            "Timeline: anime.timeline() → createTimeline()",
            "Stagger: delay: anime.stagger() → stagger() function",
            "Easing: easing: 'easeOutQuad' → ease: 'out(2)'",
            "Import: import anime → import { animate, createTimeline } from 'animejs'"
        ]
    }
    config_v4.write_text(json.dumps(config, indent=2, ensure_ascii=False), encoding='utf-8')
    print(f"   ✅ {config_v4} criado")
    
    # 6. Atualizar README
    print("\n6️⃣  Atualizando documentação...")
    readme_v4 = Path("README_V4.md")
    readme_content = f"""# AnimeJS Generator - v4 API

## 🚀 Migração Concluída

**Data**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**Backup**: `{backup_dir}`

## 📝 Mudanças Principais

### API v3 → v4

| Recurso | v3 | v4 |
|---------|----|----|
| **Import** | `import anime from 'animejs'` | `import {{ animate }} from 'animejs'` |
| **Animação** | `anime({{ ... }})` | `animate('.element', {{ ... }})` |
| **Timeline** | `anime.timeline()` | `createTimeline()` |
| **Stagger** | `delay: anime.stagger(100)` | `stagger(100)` (parâmetro) |
| **Easing** | `easing: 'easeOutQuad'` | `ease: 'out(2)'` |

### Exemplos v4

```javascript
// Animação simples
import {{ animate }} from 'animejs'

animate('.element', {{
  translateY: [-50, 0],
  opacity: [0, 1],
  duration: 800,
  ease: 'out(3)'
}})

// Com stagger
import {{ animate, stagger }} from 'animejs'

animate('.items', {{
  scale: [0, 1],
  duration: 600
}}, stagger(100))

// Timeline
import {{ createTimeline }} from 'animejs'

const tl = createTimeline()
tl.add('.element', {{ opacity: [0, 1] }})
  .add('.element', {{ scale: [1, 1.2] }})
```

## 🔙 Reverter para v3

Se necessário, restaure os backups:

```bash
# Restaurar prompt
cp {backup_dir}/prompt_runtime_v3.txt generator/prompt_runtime.txt

# Restaurar dataset
cp {backup_dir}/samples_v3.jsonl data/samples.jsonl

# Re-treinar
python training/sft_lora.py
```

## 📊 Dataset v4

- **Samples**: {len(samples_v4.read_text(encoding='utf-8').strip().split('\n')) if samples_v4.exists() else 0}
- **API**: v4 modular
- **Cobertura**: básico + avançado
- **Formato**: React TypeScript

## 🎯 Próximos Passos

1. **Re-treinar modelo**: `python training/sft_lora.py`
2. **Testar geração**: `python generator/cli.py --intent example_intent.json`
3. **RLHF**: `./rlhf_pipeline.ps1`

## 📚 Documentação v4

- [AnimeJS v4 Docs](https://animejs.com)
- [Migration Guide](https://animejs.com/documentation/v4/migration)
- [Examples](https://animejs.com/documentation/v4/examples)
"""
    readme_v4.write_text(readme_content, encoding='utf-8')
    print(f"   ✅ {readme_v4} criado")
    
    print("\n" + "="*60)
    print("✅ Migração Concluída com Sucesso!")
    print("="*60)
    print()
    print("📋 Resumo:")
    print(f"   • Backup em: {backup_dir}")
    print(f"   • Prompt atualizado: generator/prompt_runtime.txt")
    print(f"   • Dataset atualizado: data/samples.jsonl")
    print(f"   • Config: config_v4.json")
    print(f"   • Docs: README_V4.md")
    print()
    print("🎯 Próximos Passos:")
    print("   1. Re-treinar modelo: python training/sft_lora.py")
    print("   2. Testar: python generator/cli.py --intent example_intent.json")
    print("   3. RLHF: ./rlhf_pipeline.ps1")
    print()
    print("🔙 Para reverter:")
    print(f"   cp {backup_dir}/prompt_runtime_v3.txt generator/prompt_runtime.txt")
    print(f"   cp {backup_dir}/samples_v3.jsonl data/samples.jsonl")
    print()
    
    return True

if __name__ == "__main__":
    try:
        success = migrate_to_v4()
        if not success:
            print("\n❌ Migração falhou! Verifique os erros acima.")
            exit(1)
    except Exception as e:
        print(f"\n❌ Erro durante migração: {e}")
        import traceback
        traceback.print_exc()
        exit(1)
