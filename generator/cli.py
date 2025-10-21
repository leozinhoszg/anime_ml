import json, argparse
import sys
from pathlib import Path

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))

from generator.infer import generate_code

p = argparse.ArgumentParser()
p.add_argument('--intent', required=True)
p.add_argument('--target', default='react_component', choices=['react_component','html_script'])
p.add_argument('--out', required=True)
args = p.parse_args()
intent = json.load(open(args.intent,'r',encoding='utf-8'))
code = generate_code(intent, args.target)
open(args.out,'w',encoding='utf-8').write(code)
print(f'✔ Código gerado em {args.out}')
