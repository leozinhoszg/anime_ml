import json
import glob

print("Verificando estrutura dos intents...\n")

for f in glob.glob('*_intent.json'):
    with open(f, encoding='utf-8-sig') as file:
        data = json.load(file)
        keys = set(data.keys())
        
        if keys == {'targets', 'sequence', 'meta'}:
            print(f'✅ {f}: estrutura OK')
        else:
            print(f'⚠️  {f}: campos = {list(keys)}')
