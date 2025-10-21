"""
Importa exemplos oficiais do AnimeJS para o dataset de treinamento
"""
import json
import re
from pathlib import Path
from typing import Dict, List, Optional

OFFICIAL_EXAMPLES_PATH = Path(r"c:\Users\Lguimaraes\Downloads\Machine_Learning\anime-master\anime-master\examples")
SAMPLES_FILE = Path("data/samples.jsonl")

def extract_anime_code(js_content: str) -> Optional[str]:
    """Extrai código relevante do anime.js do arquivo JS"""
    # Remove comentários
    js_content = re.sub(r'//.*?\n', '\n', js_content)
    js_content = re.sub(r'/\*.*?\*/', '', js_content, flags=re.DOTALL)
    
    # Procura por anime({ ou anime.timeline(
    anime_calls = re.findall(
        r'(anime(?:\.timeline)?\s*\([^)]*\{[^}]*\}[^)]*\))',
        js_content,
        re.DOTALL
    )
    
    if anime_calls:
        return '\n'.join(anime_calls[:3])  # Primeiras 3 chamadas
    return None

def parse_example_folder(folder: Path) -> Optional[Dict]:
    """Parse de uma pasta de exemplo oficial"""
    # Procura por index.js ou main.js
    js_files = list(folder.glob("*.js"))
    if not js_files:
        return None
    
    js_file = js_files[0]
    js_content = js_file.read_text(encoding='utf-8', errors='ignore')
    
    # Extrai código anime
    anime_code = extract_anime_code(js_content)
    if not anime_code:
        return None
    
    # Tenta inferir intent_json básico do código
    intent = {
        "targets": ".element",  # Placeholder
        "sequence": [{"duration": 1000}],
        "meta": {
            "description": f"Official example: {folder.name}",
            "tags": ["official", folder.name.replace("-", "_")]
        }
    }
    
    # Tenta extrair targets real
    targets_match = re.search(r'targets:\s*[\'"]([^\'"]+)[\'"]', anime_code)
    if targets_match:
        intent["targets"] = targets_match.group(1)
    
    # Converte para React component wrapper
    react_code = f"""import React, {{ useEffect, useRef }} from 'react'
import anime from 'animejs'

export default function {folder.name.replace('-', '_').title()}Example() {{
  const rootRef = useRef<HTMLDivElement>(null)
  
  useEffect(() => {{
    if (!rootRef.current) return
    
    // Código do exemplo oficial
    {anime_code}
    
    return () => {{
      anime.remove(rootRef.current)
    }}
  }}, [])
  
  return <div ref={{rootRef}} className="example-container" />
}}"""
    
    return {
        "intent_json": intent,
        "target": "react_component",
        "code": react_code,
        "source": f"official/{folder.name}"
    }

def import_official_examples():
    """Importa todos exemplos oficiais para o dataset"""
    if not OFFICIAL_EXAMPLES_PATH.exists():
        print(f"❌ Pasta de exemplos não encontrada: {OFFICIAL_EXAMPLES_PATH}")
        return
    
    print(f"📂 Processando exemplos de: {OFFICIAL_EXAMPLES_PATH}\n")
    
    # Carrega samples existentes
    existing_samples = []
    if SAMPLES_FILE.exists():
        with open(SAMPLES_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    existing_samples.append(json.loads(line))
    
    print(f"✅ {len(existing_samples)} samples existentes")
    
    # Processa cada pasta de exemplo
    new_samples = []
    for folder in sorted(OFFICIAL_EXAMPLES_PATH.iterdir()):
        if not folder.is_dir() or folder.name == "assets":
            continue
        
        try:
            sample = parse_example_folder(folder)
            if sample:
                new_samples.append(sample)
                print(f"✅ {folder.name}")
            else:
                print(f"⚠️  {folder.name}: sem código anime detectado")
        except Exception as e:
            print(f"❌ {folder.name}: {e}")
    
    print(f"\n✨ {len(new_samples)} novos exemplos processados")
    
    if new_samples:
        # Salva backup
        if SAMPLES_FILE.exists():
            backup_path = SAMPLES_FILE.with_suffix('.jsonl.backup')
            SAMPLES_FILE.rename(backup_path)
            print(f"💾 Backup salvo: {backup_path}")
        
        # Escreve samples combinados
        all_samples = existing_samples + new_samples
        with open(SAMPLES_FILE, 'w', encoding='utf-8') as f:
            for sample in all_samples:
                f.write(json.dumps(sample, ensure_ascii=False) + '\n')
        
        print(f"\n🎉 Dataset atualizado!")
        print(f"   Total: {len(all_samples)} samples ({len(existing_samples)} antigos + {len(new_samples)} novos)")
        print(f"   Arquivo: {SAMPLES_FILE}")
    else:
        print("\n⚠️  Nenhum exemplo novo foi importado")

if __name__ == "__main__":
    import_official_examples()
