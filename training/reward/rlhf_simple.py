"""
Script simplificado de RLHF - usa gerador existente com cache
"""
import json
import sys
from pathlib import Path

# Adiciona raiz ao path
root_dir = Path(__file__).parent.parent.parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))

def main():
    print("="*60)
    print("RLHF Simplificado - Usando Gerador com Cache")
    print("="*60)
    
    # Importa função de geração (já tem cache!)
    from generator.infer import generate_code
    from training.reward.build_telemetry import generate_and_evaluate
    
    # Carrega intents
    intents = []
    if Path('example_intent.json').exists():
        intents.append(json.load(open('example_intent.json', 'r', encoding='utf-8-sig')))
    
    if not intents:
        print("❌ Nenhum intent encontrado!")
        return
    
    print(f"\nTotal de intents: {len(intents)}")
    print("\nGerando e avaliando código...\n")
    
    good_examples = []
    
    for i, intent in enumerate(intents):
        print(f"Sample {i+1}/{len(intents)}")
        
        # Gera e avalia (usa cache!)
        result = generate_and_evaluate(intent, 'react_component')
        
        print(f"  Score: {result['score']:.3f}")
        print(f"  Erros: {'Sim' if result['has_errors'] else 'Não'}")
        
        # Adiciona se bom (score > 0.6)
        if result['score'] > 0.6:
            good_examples.append({
                'intent_json': intent,
                'target': 'react_component',
                'code': result['code']
            })
    
    # Adiciona ao dataset
    if good_examples:
        print(f"\n✅ Encontrados {len(good_examples)} exemplos bons!")
        print("Adicionando ao dataset...")
        
        with open('data/samples.jsonl', 'a', encoding='utf-8') as f:
            for example in good_examples:
                f.write(json.dumps(example, ensure_ascii=False) + '\n')
        
        print("✅ Dataset atualizado!")
        print(f"\nDataset agora tem mais {len(good_examples)} samples!")
        print("\nRe-treine o modelo:")
        print("python training/sft_lora.py")
    else:
        print("\n⚠️  Nenhum exemplo bom (score > 0.6)")
    
    print("\n" + "="*60)
    print("RLHF Concluído!")
    print("="*60)

if __name__ == '__main__':
    main()
