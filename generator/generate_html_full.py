"""
Gera HTML completo (HTML + CSS + JS) em um único arquivo
"""
import json
import argparse
import sys
from pathlib import Path

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))

from generator.infer import generate_code

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Animação AnimeJS</title>
    <script src="https://cdn.jsdelivr.net/npm/animejs@3.2.1/lib/anime.min.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
        }}

        .card {{
            background: white;
            border-radius: 12px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            padding: 32px;
            max-width: 400px;
            width: 100%;
        }}

        .card h2 {{
            color: #333;
            margin-bottom: 16px;
            font-size: 24px;
        }}

        .card p {{
            color: #666;
            line-height: 1.6;
            font-size: 16px;
        }}

        /* Adicione seus estilos customizados aqui */
    </style>
</head>
<body>
    <!-- Estrutura HTML -->
    <div class="card">
        <h2>Animação com AnimeJS</h2>
        <p>Este é um exemplo de animação gerada automaticamente pelo modelo treinado!</p>
    </div>

    <!-- Script de Animação -->
    <script>
        // Código gerado pelo modelo
{javascript_code}
    </script>
</body>
</html>
"""

def generate_html_full(intent_path, output_path):
    """
    Gera HTML completo com animação
    """
    print(f"Carregando intent de: {intent_path}")
    intent = json.load(open(intent_path, 'r', encoding='utf-8'))
    
    print("Gerando código JavaScript...")
    js_code = generate_code(intent, 'html_script')
    
    # Indenta o código JS
    indented_js = '\n'.join(['        ' + line for line in js_code.split('\n')])
    
    # Monta HTML completo
    html_content = HTML_TEMPLATE.format(javascript_code=indented_js)
    
    print(f"Salvando HTML em: {output_path}")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("✅ HTML completo gerado com sucesso!")
    print(f"\nPara visualizar:")
    print(f"1. Abra o arquivo: {output_path}")
    print(f"2. Ou execute: start {output_path}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Gera HTML completo com animação AnimeJS')
    parser.add_argument('--intent', required=True, help='Arquivo JSON com a intent')
    parser.add_argument('--out', required=True, help='Arquivo HTML de saída')
    
    args = parser.parse_args()
    
    generate_html_full(args.intent, args.out)
