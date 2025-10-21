# 📋 Project Summary - animejs-gen

## 🎯 O que é este projeto?

**animejs-gen** é um gerador de código AnimeJS baseado em Machine Learning que converte intenções declarativas (JSON DSL) em código funcional para React e HTML.

---

## 📁 Estrutura do Repositório

```
animejs-gen/
├── 📄 README.md              ⭐ Comece aqui - visão geral completa
├── 📄 QUICKSTART.md          🚀 Tutorial rápido (5 minutos)
├── 📄 CONTRIBUTING.md        🤝 Guia de contribuição
├── 📄 CHANGELOG.md           📝 Histórico de versões
├── 📄 LICENSE                ⚖️ MIT License
│
├── 📂 data/                  💾 Dados de treinamento
│   ├── samples.jsonl        ← Pares (intent → code)
│   ├── licenses.csv         ← Licenças das dependências
│   └── schemas/
│       └── intent.schema.json ← Definição da DSL
│
├── 📂 training/              🎓 Pipeline de treinamento
│   ├── sft_lora.py          ← Script principal de fine-tuning
│   ├── reward/              ← Reward model + RLHF (opcional)
│   └── templates/           ← Templates de prompt
│
├── 📂 generator/             🤖 Gerador de código
│   ├── infer.py             ← Engine de inferência
│   ├── cli.py               ← Interface CLI
│   ├── api.py               ← REST API (FastAPI)
│   └── prompt_runtime.txt   ← Prompt do sistema
│
├── 📂 eval/                  📊 Sistema de avaliação
│   ├── runner.mjs           ← Playwright test runner
│   ├── metrics.ts           ← Cálculo de métricas (FPS, std)
│   ├── babellint.mjs        ← Linter AST customizado
│   └── examples/            ← HTML shells e exemplos
│
├── 📂 docs/                  📚 Documentação detalhada
│   ├── API.md               ← Referência completa da API
│   ├── ARCHITECTURE.md      ← Design do sistema
│   └── DSL.md               ← Especificação da DSL
│
├── 📂 lint/                  ✅ Configuração de linting
├── 📂 extensions/            🔌 Extensões (VS Code futuro)
├── 📂 tests/                 🧪 Testes unitários
│
├── 📄 package.json           📦 Dependências Node
├── 📄 pyproject.toml         📦 Metadados Python
├── 📄 requirements.txt       📦 Dependências Python
├── 📄 setup.py               📦 Instalação Python
├── 📄 tsconfig.json          ⚙️ Config TypeScript
├── 📄 Makefile               ⚙️ Comandos úteis
└── 📄 example_intent.json    💡 Exemplo pronto para uso
```

---

## 🚦 Início Rápido

### 1. Instalação (2 minutos)
```bash
# Python
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt

# Node
npm install
```

### 2. Testar Estrutura (1 minuto)
```bash
# Validar samples
python -m pytest tests/ -v

# Ver exemplo
cat example_intent.json
```

### 3. Treinar Modelo (opcional, requer GPU)
```bash
python training/sft_lora.py
# Saída: out/sft/model/
```

### 4. Gerar Código
```bash
python generator/cli.py \
  --intent example_intent.json \
  --target react_component \
  --out MyAnimation.tsx
```

### 5. Iniciar API (alternativa)
```bash
uvicorn generator.api:app --reload
# Acesse: http://localhost:8000/docs
```

---

## 📖 Documentação

| Arquivo | Conteúdo |
|---------|----------|
| **README.md** | Visão geral, instalação, estrutura |
| **QUICKSTART.md** | Tutorial prático passo-a-passo |
| **docs/API.md** | REST API, Python API, CLI reference |
| **docs/DSL.md** | Especificação completa da DSL |
| **docs/ARCHITECTURE.md** | Design do sistema, fluxos de dados |
| **CONTRIBUTING.md** | Como contribuir com o projeto |

---

## 🎯 Casos de Uso

### 1. Geração via CLI
```bash
python generator/cli.py --intent my_animation.json --out result.tsx
```

### 2. Geração via API
```bash
curl -X POST http://localhost:8000/generate -d '{"intent_json": {...}}'
```

### 3. Treinar com seus dados
```bash
# Adicione samples em data/samples.jsonl
{"intent_json": {...}, "target": "react_component", "code": "..."}

# Retreine
python training/sft_lora.py
```

### 4. Avaliar performance
```bash
node eval/runner.mjs
python eval/report_aggregate.py
```

---

## 🔧 Tecnologias

### ML/AI
- **Transformers** (HuggingFace)
- **PEFT** (LoRA fine-tuning)
- **StarCoder2-7B** (modelo base)
- **TRL** (RLHF, opcional)

### Backend
- **FastAPI** (REST API)
- **Python 3.10+**

### Frontend/Eval
- **Playwright** (browser automation)
- **Babel** (AST parsing)
- **TypeScript**
- **Node 18+**

---

## 📊 Arquitetura Simplificada

```
Intent JSON → Prompt Builder → LLM (SFT) → Generated Code
                                   ↓
                            Playwright Eval
                                   ↓
                            Metrics (FPS, std)
                                   ↓
                        Reward Model (opcional)
                                   ↓
                            RLHF/PPO (opcional)
```

---

## 🎨 Exemplo de Intent → Código

**Input (Intent JSON):**
```json
{
  "targets": ".card",
  "sequence": [{
    "translateY": [-50, 0],
    "opacity": [0, 1],
    "duration": 600,
    "easing": "easeOutCubic"
  }]
}
```

**Output (React Component):**
```tsx
import React, { useEffect, useRef } from 'react'
import anime from 'animejs'

export default function CardAnimation() {
  const rootRef = useRef<HTMLDivElement>(null)
  
  useEffect(() => {
    if (!rootRef.current) return
    anime({
      targets: rootRef.current.querySelectorAll('.card'),
      translateY: [-50, 0],
      opacity: [0, 1],
      duration: 600,
      easing: 'easeOutCubic'
    })
    return () => anime.remove(rootRef.current?.querySelectorAll('.card'))
  }, [])
  
  return <div ref={rootRef}><div className="card">Card</div></div>
}
```

---

## 🔥 Features Principais

- ✅ **DSL Declarativa** - JSON schema validado
- ✅ **Multi-target** - React (TSX) ou HTML puro
- ✅ **ML-powered** - Fine-tuned LLM
- ✅ **Avaliação automática** - Métricas de performance
- ✅ **Best practices** - Linter integrado
- ✅ **Acessibilidade** - Suporte a `prefers-reduced-motion`
- ✅ **Extensível** - RLHF ready, plugin system

---

## 📝 Comandos Úteis (Makefile)

```bash
make install    # Instala todas as dependências
make train      # Treina o modelo
make generate   # Gera código de exemplo
make eval       # Avalia código gerado
make api        # Inicia API REST
make lint       # Roda linters
make clean      # Remove arquivos temporários
make test       # Roda testes
```

---

## 🐛 Troubleshooting

| Erro | Solução |
|------|---------|
| `ModuleNotFoundError` | `pip install -r requirements.txt` |
| `playwright not found` | `npm install && npx playwright install` |
| `MODEL_DIR not found` | Treine com `python training/sft_lora.py` |
| `CUDA out of memory` | Reduza `batch_size` em `sft_lora.py` |

---

## 🗺️ Roadmap

- [x] Estrutura base do projeto
- [x] Pipeline SFT com LoRA
- [x] Gerador CLI + API
- [x] Sistema de avaliação
- [x] Documentação completa
- [ ] Dataset maior (10K+ samples)
- [ ] Reward model funcional
- [ ] RLHF/PPO pipeline
- [ ] Extensão VS Code
- [ ] Web playground
- [ ] Suporte Vue/Svelte
- [ ] Animações SVG/Canvas

---

## 🤝 Contribuir

Veja [CONTRIBUTING.md](./CONTRIBUTING.md) para detalhes.

Áreas prioritárias:
- Adicionar samples de qualidade
- Testes automatizados
- Documentação
- Reward model
- VS Code extension

---

## 📄 Licença

MIT License - Veja [LICENSE](./LICENSE)

---

## 📞 Links Úteis

- **AnimeJS**: https://animejs.com
- **StarCoder2**: https://huggingface.co/bigcode/starcoder2-7b
- **Transformers**: https://huggingface.co/docs/transformers
- **Playwright**: https://playwright.dev

---

**Versão**: 0.1.0 (Beta)  
**Status**: Experimental  
**Última Atualização**: 2025-01-XX

---

## 🎉 Você está pronto!

1. Leia o **QUICKSTART.md** para começar
2. Explore o **example_intent.json**
3. Gere seu primeiro código
4. Contribua com o projeto!

**Happy coding!** 🚀
