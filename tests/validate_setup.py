"""
Script de validação do setup do animejs-gen
"""
import json
import sys
from pathlib import Path

def validate_schema():
    """Valida o schema JSON"""
    try:
        with open('data/schemas/intent.schema.json', 'r', encoding='utf-8') as f:
            schema = json.load(f)
        print(f"[OK] Schema JSON valido - Title: {schema['title']}")
        return True
    except Exception as e:
        print(f"[ERRO] Schema: {e}")
        return False

def validate_samples():
    """Valida os samples JSONL"""
    try:
        samples = []
        with open('data/samples.jsonl', 'r', encoding='utf-8') as f:
            for i, line in enumerate(f, 1):
                sample = json.loads(line)
                # Valida estrutura
                assert 'intent_json' in sample, f"Linha {i}: falta 'intent_json'"
                assert 'target' in sample, f"Linha {i}: falta 'target'"
                assert 'code' in sample, f"Linha {i}: falta 'code'"
                assert sample['target'] in ['react_component', 'html_script'], f"Linha {i}: target invalido"
                samples.append(sample)
        
        react_count = sum(1 for s in samples if s['target'] == 'react_component')
        html_count = len(samples) - react_count
        
        print(f"[OK] {len(samples)} samples validos")
        print(f"     React: {react_count}, HTML: {html_count}")
        return True
    except Exception as e:
        print(f"[ERRO] Samples: {e}")
        return False

def validate_example():
    """Valida o example_intent.json"""
    try:
        with open('example_intent.json', 'r', encoding='utf-8') as f:
            intent = json.load(f)
        assert 'targets' in intent
        assert 'sequence' in intent
        print(f"[OK] example_intent.json valido")
        return True
    except Exception as e:
        print(f"[ERRO] Example intent: {e}")
        return False

def check_python_modules():
    """Verifica se módulos Python estão acessíveis"""
    errors = []
    missing_deps = []
    
    # Tenta importar módulos principais
    modules_to_check = [
        'training.sft_lora',
        'training.templates.format_sample',
        'generator.infer',
        'generator.cli',
        'generator.api'
    ]
    
    for module_name in modules_to_check:
        try:
            __import__(module_name)
            print(f"[OK] Modulo {module_name} acessivel")
        except ModuleNotFoundError as e:
            # Falta de dependência externa (transformers, datasets, etc)
            if 'transformers' in str(e) or 'datasets' in str(e) or 'fastapi' in str(e) or 'peft' in str(e):
                missing_deps.append(f"{module_name}: precisa instalar dependencias")
                print(f"[AVISO] Modulo {module_name}: falta instalar dependencias Python")
            else:
                errors.append(f"Modulo {module_name}: {e}")
        except ImportError as e:
            errors.append(f"Modulo {module_name}: {e}")
        except Exception as e:
            # Outros erros
            errors.append(f"Modulo {module_name}: {type(e).__name__} - {e}")
    
    if errors:
        print("\n[ERRO] Erros criticos nos modulos:")
        for err in errors:
            print(f"  {err}")
        return False
    
    if missing_deps:
        print("\n[INFO] Alguns modulos precisam de dependencias (execute: pip install -r requirements.txt)")
    
    return True

def check_files_exist():
    """Verifica se arquivos críticos existem"""
    critical_files = [
        'data/samples.jsonl',
        'data/schemas/intent.schema.json',
        'data/licenses.csv',
        'training/sft_lora.py',
        'training/templates/prompt_instructions.txt',
        'training/templates/format_sample.py',
        'generator/infer.py',
        'generator/cli.py',
        'generator/api.py',
        'generator/prompt_runtime.txt',
        'example_intent.json',
        'package.json',
        'pyproject.toml',
        'requirements.txt',
        'README.md',
    ]
    
    missing = []
    for file_path in critical_files:
        if not Path(file_path).exists():
            missing.append(file_path)
        else:
            print(f"[OK] {file_path} existe")
    
    if missing:
        print("\n[ERRO] Arquivos faltando:")
        for f in missing:
            print(f"  - {f}")
        return False
    return True

def main():
    print("=" * 60)
    print("Validacao do Setup - animejs-gen")
    print("=" * 60)
    print()
    
    results = []
    
    print("1. Verificando arquivos criticos...")
    results.append(("Arquivos", check_files_exist()))
    print()
    
    print("2. Validando schema JSON...")
    results.append(("Schema", validate_schema()))
    print()
    
    print("3. Validando samples...")
    results.append(("Samples", validate_samples()))
    print()
    
    print("4. Validando example intent...")
    results.append(("Example", validate_example()))
    print()
    
    print("5. Verificando modulos Python...")
    results.append(("Modulos", check_python_modules()))
    print()
    
    print("=" * 60)
    print("RESUMO")
    print("=" * 60)
    
    all_passed = True
    for name, passed in results:
        status = "[OK]" if passed else "[FALHOU]"
        print(f"{status} {name}")
        if not passed:
            all_passed = False
    
    print()
    if all_passed:
        print("==> SUCESSO: Todos os testes passaram!")
        print()
        print("Proximos passos:")
        print("1. Instalar dependencias: pip install -r requirements.txt")
        print("2. Instalar Node deps: npm install")
        print("3. Treinar modelo: python training/sft_lora.py")
        return 0
    else:
        print("==> FALHA: Alguns testes falharam. Verifique os erros acima.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
