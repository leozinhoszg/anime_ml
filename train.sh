#!/bin/bash
# Shell script para treinar o modelo animejs-gen
# Uso: ./train.sh [options]

set -e

BASE_MODEL="bigcode/starcoder2-7b"
EPOCHS=5

function show_help() {
    echo "=== AnimejsGen Training Script ==="
    echo ""
    echo "Uso:"
    echo "  ./train.sh                      # Treino padrão"
    echo "  ./train.sh --epochs 10          # 10 épocas"
    echo "  ./train.sh --model codellama/CodeLlama-7b-hf"
    echo ""
    echo "Opções:"
    echo "  --model MODEL    Modelo base do HuggingFace (default: starcoder2-7b)"
    echo "  --epochs NUM     Número de épocas (default: 5)"
    echo "  --help           Mostra esta mensagem"
    echo ""
    echo "Exemplos:"
    echo "  ./train.sh"
    echo "  ./train.sh --epochs 10 --model Salesforce/codegen-2B-mono"
    echo ""
    exit 0
}

# Parse argumentos
while [[ $# -gt 0 ]]; do
    case $1 in
        --model)
            BASE_MODEL="$2"
            shift 2
            ;;
        --epochs)
            EPOCHS="$2"
            shift 2
            ;;
        --help)
            show_help
            ;;
        *)
            echo "Opção desconhecida: $1"
            show_help
            ;;
    esac
done

echo "=== AnimejsGen Training ==="
echo ""

# Verifica ambiente virtual
if [ ! -d ".venv" ]; then
    echo "❌ Ambiente virtual não encontrado!"
    echo "Execute: python3 -m venv .venv"
    exit 1
fi

# Ativa ambiente
echo "Ativando ambiente virtual..."
source .venv/bin/activate

# Verifica dependências
echo "Verificando dependências..."
for dep in transformers torch peft datasets; do
    if ! python -c "import $dep" 2>/dev/null; then
        echo "❌ Dependência $dep não instalada!"
        echo "Execute: pip install -r requirements.txt"
        exit 1
    fi
done

# Verifica samples
echo "Verificando samples..."
if [ ! -f "data/samples.jsonl" ]; then
    echo "❌ Arquivo data/samples.jsonl não encontrado!"
    exit 1
fi

sample_count=$(wc -l < data/samples.jsonl)
echo "✅ $sample_count samples encontrados"
echo ""

# Info do treino
echo "=== Configuração do Treino ==="
echo "Modelo base:    $BASE_MODEL"
echo "Épocas:         $EPOCHS"
echo "Samples:        $sample_count"
echo "Output dir:     out/sft/model"
echo ""

# Confirma
read -p "Iniciar treino? (s/N) " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Ss]$ ]]; then
    echo "Treino cancelado."
    exit 0
fi

# Define variáveis de ambiente
export BASE_MODEL=$BASE_MODEL
export NUM_EPOCHS=$EPOCHS

echo ""
echo "=== Iniciando Treino ==="
echo "Isso pode levar de 5 minutos (GPU) até algumas horas (CPU)..."
echo ""

# Executa treino
if python training/sft_lora.py; then
    echo ""
    echo "=== ✅ Treino Concluído com Sucesso! ==="
    echo ""
    echo "Modelo salvo em: out/sft/model/"
    echo ""
    echo "Próximos passos:"
    echo "1. Testar geração:"
    echo "   python generator/cli.py --intent example_intent.json --out test.tsx"
    echo ""
    echo "2. Iniciar API:"
    echo "   uvicorn generator.api:app --reload"
    echo ""
    echo "3. Avaliar performance:"
    echo "   node eval/runner.mjs"
    echo ""
else
    echo ""
    echo "❌ Erro durante o treino!"
    echo "Verifique os logs acima para detalhes."
    exit 1
fi
