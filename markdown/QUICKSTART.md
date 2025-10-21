# 🚀 Quickstart

Guia rápido para começar a usar o **animejs-gen** em 5 minutos.

## 1. Instalação Rápida

```bash
# Clone ou navegue até o diretório
cd animejs-gen

# Python (escolha uma opção)
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
pip install -r requirements.txt

# Node
npm install
```

## 2. Primeiro Exemplo - Gerar Código

Crie um arquivo `example_intent.json`:

```json
{
  "targets": ".card",
  "sequence": [
    {
      "translateY": [-50, 0],
      "opacity": [0, 1],
      "duration": 600,
      "easing": "easeOutCubic"
    }
  ]
}
```

**Sem treinar modelo** (use o código de fallback para testar a estrutura):

```bash
# Teste a CLI (vai falhar se não houver modelo, mas mostra a estrutura)
python generator/cli.py --intent example_intent.json --target react_component --out test_output.tsx
```

## 3. Treinar Modelo (Opcional, requer GPU)

```bash
# Verifica samples de exemplo
cat data/samples.jsonl

# Treina o modelo (leva alguns minutos/horas dependendo da GPU)
python training/sft_lora.py

# Após o treino, o modelo estará em: out/sft/model/
```

## 4. Gerar com Modelo Treinado

```bash
# Define o diretório do modelo (se diferente do padrão)
export MODEL_DIR=out/sft/model

# Gera código React
python generator/cli.py \
  --intent example_intent.json \
  --target react_component \
  --out MyAnimation.tsx

# Gera código HTML puro
python generator/cli.py \
  --intent example_intent.json \
  --target html_script \
  --out animation.html
```

## 5. API REST (alternativa à CLI)

```bash
# Inicia servidor
uvicorn generator.api:app --reload --port 8000

# Em outro terminal, faça request
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d @- <<EOF
{
  "intent_json": {
    "targets": ".box",
    "sequence": [{
      "scale": [0, 1],
      "rotate": [0, 360],
      "duration": 1000,
      "easing": "easeInOutQuad"
    }]
  },
  "target": "html_script"
}
EOF
```

## 6. Avaliar Código Gerado

```bash
# Cria exemplo de código para avaliar
echo 'anime({ targets: ".card", translateY: [0, 100], duration: 800 })' > test_code.js

# Avalia performance (requer modelo gerado)
node eval/runner.mjs

# Ver relatório
python eval/report_aggregate.py
```

## 7. Validar Código (Linter)

```bash
# Valida boas práticas do AnimeJS
node eval/babellint.mjs test_code.js
```

## Próximos Passos

- ✅ Adicionar mais samples em `data/samples.jsonl`
- ✅ Experimentar diferentes intents
- ✅ Treinar reward model para RLHF
- ✅ Integrar com seu projeto React/HTML

## Exemplos de Intent

### Fade In + Slide
```json
{
  "targets": ".item",
  "sequence": [{
    "translateX": [-30, 0],
    "opacity": [0, 1],
    "duration": 500
  }]
}
```

### Stagger List
```json
{
  "targets": ".list-item",
  "sequence": [{
    "translateY": [20, 0],
    "opacity": [0, 1],
    "duration": 400,
    "delay": 100
  }],
  "stagger": {
    "each": 50,
    "from": "first"
  }
}
```

### Bounce
```json
{
  "targets": ".ball",
  "sequence": [{
    "translateY": [0, -100, 0],
    "duration": 1000,
    "easing": "easeInOutQuad",
    "loop": true
  }]
}
```

## Estrutura de Saída

```
out/
├── sft/              # Modelo treinado (SFT)
│   └── model/
├── reward/           # Reward model (RLHF)
│   └── model/
└── eval/             # Resultados de avaliação
    └── [sample_id]/
        ├── index.html
        └── metrics.json
```

## Troubleshooting

**Erro: "No module named 'transformers'"**
```bash
pip install -r requirements.txt
```

**Erro: "playwright not found"**
```bash
npm install
npx playwright install
```

**Erro: "MODEL_DIR não encontrado"**
- Você precisa treinar o modelo primeiro OU
- Baixar um modelo pré-treinado compatível

**GPU Out of Memory**
- Reduza `per_device_train_batch_size` em `training/sft_lora.py`
- Use `gradient_accumulation_steps` maior

---

**Pronto!** Você está executando o animejs-gen 🎉
