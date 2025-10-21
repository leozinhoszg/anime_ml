# animejs-gen

Gerador de código AnimeJS (HTML/React) a partir de intenções (DSL JSON ou texto).

## Requisitos
- Python 3.10+
- Node 18+
- GPU opcional (acelera treino)

## Instalação

### Python
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate

pip install -e .
# ou instale diretamente as dependências
pip install transformers>=4.44 accelerate datasets peft trl torch fastapi uvicorn
```

### Node/NPM
```bash
npm install
# ou
pnpm install
# ou
yarn install
```

## Estrutura do Projeto

```
animejs-gen/
├── data/                      # Dados de treinamento
│   ├── samples.jsonl         # Amostras intent→code
│   ├── licenses.csv          # Licenças das dependências
│   └── schemas/
│       └── intent.schema.json # Schema JSON da DSL
├── training/                  # Pipeline de treinamento
│   ├── sft_lora.py           # Fine-tuning supervisionado com LoRA
│   ├── reward/               # Modelos de reward e RLHF
│   │   ├── build_telemetry.py
│   │   ├── train_reward.py
│   │   └── ppo_rlhf.py
│   └── templates/
│       ├── prompt_instructions.txt
│       └── format_sample.py
├── eval/                      # Sistema de avaliação
│   ├── runner.mjs            # Runner Playwright
│   ├── metrics.ts            # Cálculo de métricas
│   ├── babellint.mjs         # Linter AST
│   ├── report_aggregate.py   # Agregação de resultados
│   └── examples/
│       ├── index.html
│       ├── react_mount.tsx
│       └── server.mjs
├── generator/                 # Gerador de código
│   ├── infer.py              # Inferência do modelo
│   ├── cli.py                # Interface CLI
│   ├── api.py                # API FastAPI
│   └── prompt_runtime.txt
├── lint/                      # Regras de qualidade
│   ├── .eslintrc.cjs
│   ├── .prettierrc
│   └── rules.md
└── extensions/
    └── vscode/               # Extensão VS Code (futuro)
```

## Uso

### 1. Treinar o modelo

**Dataset**: 13 samples de animações baseados nos exemplos oficiais do AnimeJS

```bash
# Opção 1: Script automatizado (Windows)
.\train.ps1

# Opção 2: Script automatizado (Linux/Mac)
./train.sh

# Opção 3: Manual
python training/sft_lora.py

# Opção 4: Make
make train
```

Saída: `out/sft/model/` com modelo treinado

**Ver dataset info**: `cat TRAINING_DATA_INFO.md` ou `make info`

### 2. Gerar código via CLI

Crie um arquivo de intent JSON (exemplo `my_intent.json`):
```json
{
  "targets": ".card",
  "sequence": [
    {
      "translateY": [-100, 0],
      "opacity": [0, 1],
      "duration": 800,
      "easing": "easeOutExpo"
    }
  ]
}
```

Gere o código:
```bash
python generator/cli.py --intent my_intent.json --target react_component --out output.tsx
```

### 3. API REST

Inicie o servidor:
```bash
uvicorn generator.api:app --reload
```

Faça requisição:
```bash
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{
    "intent_json": {
      "targets": ".box",
      "sequence": [{"scale": [0, 1], "duration": 500}]
    },
    "target": "html_script"
  }'
```

### 4. Avaliar código gerado

```bash
# Avaliar um arquivo
node eval/runner.mjs

# Ver métricas agregadas
python eval/report_aggregate.py
```

### 5. Lint/Validação

```bash
# Rodar linter customizado
node eval/babellint.mjs <arquivo.js>

# ESLint padrão
npx eslint <arquivo.js>
```

## DSL de Intenção

A DSL segue o schema em `data/schemas/intent.schema.json`. Exemplo completo:

```json
{
  "targets": ".element",
  "mode": "timeline",
  "sequence": [
    {
      "translateX": [0, 100],
      "translateY": [0, 50],
      "scale": [1, 1.5],
      "rotate": [0, 45],
      "opacity": [1, 0.8],
      "duration": 1000,
      "delay": 0,
      "easing": "easeInOutQuad",
      "loop": false,
      "direction": "normal"
    }
  ],
  "stagger": {
    "each": 100,
    "from": "first"
  },
  "delay": 0,
  "reducedMotion": {
    "mode": "shorten",
    "factor": 0.35
  },
  "meta": {
    "description": "Animação de entrada",
    "tags": ["fade", "slide"]
  }
}
```

## Métricas de Avaliação

O sistema coleta automaticamente:
- **FPS**: Frames por segundo durante a animação
- **Frame Std**: Desvio padrão entre frames (smoothness)
- **Duration**: Tempo total de execução
- **Frames**: Total de frames capturados

## Desenvolvimento

### Adicionar novos samples

**Dataset atual**: 13 samples cobrindo:
- Fade in/out animations
- Stagger effects  
- Timeline sequences
- Loop animations
- Transform combinations

Edite `data/samples.jsonl` seguindo o formato:
```json
{"intent_json": {...}, "target": "react_component|html_script", "code": "..."}
```

**Ver guia completo**: [TRAINING_DATA_INFO.md](./TRAINING_DATA_INFO.md)

### Treinar reward model

```bash
# 1. Coletar telemetria
python training/reward/build_telemetry.py

# 2. Treinar modelo de reward
python training/reward/train_reward.py

# 3. Aplicar RLHF
python training/reward/ppo_rlhf.py
```

## Roadmap

- [ ] Suporte a mais frameworks (Vue, Svelte)
- [ ] Dataset maior e mais diverso
- [ ] Reward model baseado em métricas + feedback humano
- [ ] Pipeline RLHF completo
- [ ] Extensão VS Code funcional
- [ ] Suporte a animações complexas (SVG, Canvas)
- [ ] Web playground interativo

## Licenças

Ver `data/licenses.csv` para todas as dependências.

## Contribuindo

1. Fork o repositório
2. Crie uma branch (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -am 'Add feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Crie um Pull Request

## Arquitetura do Sistema

```mermaid
graph TD
    A[DSL Intent JSON] --> B[SFT Model]
    B --> C[Generated Code]
    C --> D[Playwright Eval]
    D --> E[Metrics]
    E --> F[Reward Model]
    F --> G[RLHF/PPO]
    G --> B
```

## Créditos

- **AnimeJS**: Julian Garnier
- **StarCoder2**: BigCode Project
- **Transformers**: HuggingFace
- **Playwright**: Microsoft

---

**Projeto**: animejs-gen  
**Modelo Base**: bigcode/starcoder2-7b  
**Python**: 3.10+  
**Node**: 18+
