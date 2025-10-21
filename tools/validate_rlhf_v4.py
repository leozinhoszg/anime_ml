"""
Valida que o sistema RLHF v4 está configurado corretamente
"""
import json
from pathlib import Path

def validate_rlhf_v4():
    print("="*60)
    print("Validação RLHF v4")
    print("="*60)
    print()
    
    issues = []
    warnings = []
    
    # 1. Verificar pasta intents
    print("1️⃣  Verificando pasta intents/...")
    intents_dir = Path('intents')
    if not intents_dir.exists():
        issues.append("Pasta intents/ não existe")
        print("   ❌ Pasta intents/ não encontrada")
    else:
        intent_files = list(intents_dir.glob('*_intent.json'))
        if not intent_files:
            warnings.append("Pasta intents/ vazia")
            print(f"   ⚠️  Pasta existe mas está vazia")
        else:
            print(f"   ✅ {len(intent_files)} arquivos encontrados")
            
            # Valida cada intent
            for f in intent_files:
                try:
                    data = json.loads(f.read_text(encoding='utf-8-sig'))
                    required = ['targets', 'sequence']
                    missing = [k for k in required if k not in data]
                    if missing:
                        issues.append(f"{f.name}: faltando {missing}")
                        print(f"   ❌ {f.name}: faltando {missing}")
                except Exception as e:
                    issues.append(f"{f.name}: erro ao ler - {e}")
                    print(f"   ❌ {f.name}: {e}")
    
    # 2. Verificar prompt v4
    print("\n2️⃣  Verificando prompt v4...")
    prompt_file = Path('generator/prompt_runtime.txt')
    if not prompt_file.exists():
        issues.append("Prompt não existe")
        print("   ❌ generator/prompt_runtime.txt não encontrado")
    else:
        prompt_content = prompt_file.read_text(encoding='utf-8')
        if 'animate' in prompt_content or 'createTimeline' in prompt_content:
            print("   ✅ Prompt contém API v4 (animate/createTimeline)")
        else:
            warnings.append("Prompt pode não ter API v4")
            print("   ⚠️  Prompt não menciona API v4")
    
    # 3. Verificar dataset v4
    print("\n3️⃣  Verificando dataset v4...")
    samples_file = Path('data/samples.jsonl')
    if not samples_file.exists():
        issues.append("Dataset não existe")
        print("   ❌ data/samples.jsonl não encontrado")
    else:
        lines = samples_file.read_text(encoding='utf-8').strip().split('\n')
        print(f"   📊 {len(lines)} samples no dataset")
        
        # Verifica se tem código v4
        has_v4 = False
        has_v3 = False
        for line in lines[:5]:  # Checa primeiros 5
            try:
                data = json.loads(line)
                code = data.get('code', '')
                if 'import { animate' in code or 'from \'animejs\'' in code:
                    has_v4 = True
                if 'import anime from' in code:
                    has_v3 = True
            except:
                pass
        
        if has_v4:
            print("   ✅ Dataset contém código v4")
        elif has_v3:
            warnings.append("Dataset parece ter código v3")
            print("   ⚠️  Dataset parece conter código v3 (não v4)")
        else:
            warnings.append("Não conseguiu detectar versão do dataset")
            print("   ⚠️  Não conseguiu detectar versão da API no dataset")
    
    # 4. Verificar arquivos RLHF
    print("\n4️⃣  Verificando arquivos RLHF...")
    rlhf_files = [
        'training/reward/build_telemetry.py',
        'training/reward/train_reward.py',
        'training/reward/ppo_rlhf.py'
    ]
    for f in rlhf_files:
        p = Path(f)
        if not p.exists():
            issues.append(f"{f} não existe")
            print(f"   ❌ {f} não encontrado")
        else:
            # Verifica se foi atualizado para usar intents/
            content = p.read_text(encoding='utf-8')
            if 'intents' in content or 'Path(\'intents\')' in content:
                print(f"   ✅ {f} atualizado (usa pasta intents/)")
            else:
                warnings.append(f"{f} pode não usar pasta intents/")
                print(f"   ⚠️  {f} pode não usar pasta intents/")
    
    # 5. Verificar modelo treinado
    print("\n5️⃣  Verificando modelo...")
    model_path = Path('out/sft/model')
    if not model_path.exists():
        warnings.append("Modelo não treinado ainda")
        print("   ⚠️  Modelo não encontrado em out/sft/model/")
        print("      Execute: python training/sft_lora.py")
    else:
        print("   ✅ Modelo existe em out/sft/model/")
    
    # Resumo
    print("\n" + "="*60)
    print("RESUMO DA VALIDAÇÃO")
    print("="*60)
    
    if not issues and not warnings:
        print("\n🎉 TUDO OK! Sistema RLHF v4 está pronto!")
        print("\n📋 Próximos passos:")
        print("   1. Execute: .\\rlhf_pipeline.ps1")
        print("   2. Sistema vai:")
        print("      • Buscar intents em intents/")
        print("      • Gerar código com API v4")
        print("      • Avaliar e adicionar ao dataset")
        print("      • Re-treinar modelo")
        return True
    
    if issues:
        print(f"\n❌ {len(issues)} PROBLEMA(S) CRÍTICO(S):")
        for i, issue in enumerate(issues, 1):
            print(f"   {i}. {issue}")
    
    if warnings:
        print(f"\n⚠️  {len(warnings)} AVISO(S):")
        for i, warning in enumerate(warnings, 1):
            print(f"   {i}. {warning}")
    
    print("\n📋 Ações Necessárias:")
    if 'Pasta intents/ não existe' in issues:
        print("   • Execute: .\\organize_intents.ps1")
    if 'Modelo não treinado' in str(warnings):
        print("   • Execute: python training/sft_lora.py")
    if 'Dataset parece ter código v3' in str(warnings):
        print("   • Recomendado: python tools/migrate_to_v4.py")
    
    print()
    return len(issues) == 0

if __name__ == "__main__":
    success = validate_rlhf_v4()
    exit(0 if success else 1)
