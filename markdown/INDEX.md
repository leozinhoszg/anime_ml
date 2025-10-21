# 📑 Index - Navegação Rápida

Guia de navegação completo do projeto **animejs-gen**.

---

## 🎯 Para Começar

### Primeira vez aqui?
1. [README.md](./README.md) - **COMECE AQUI** - Visão geral do projeto
2. [INSTALL.md](./INSTALL.md) - Guia de instalação detalhado
3. [QUICKSTART.md](./QUICKSTART.md) - Tutorial de 5 minutos
4. [example_intent.json](./example_intent.json) - Exemplo pronto para testar

### Quer entender o projeto?
- [PROJECT_SUMMARY.md](./PROJECT_SUMMARY.md) - Resumo executivo
- [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md) - Arquitetura do sistema
- [CHANGELOG.md](./CHANGELOG.md) - Histórico de versões

---

## 📚 Documentação por Tópico

### Uso e API
- [docs/API.md](./docs/API.md) - Referência completa da API (REST, Python, CLI)
- [docs/DSL.md](./docs/DSL.md) - Especificação da linguagem DSL
- [Makefile](./Makefile) - Comandos úteis (`make help`)

### Contribuição
- [CONTRIBUTING.md](./CONTRIBUTING.md) - Como contribuir
- [.github/ISSUE_TEMPLATE/bug_report.md](./.github/ISSUE_TEMPLATE/bug_report.md) - Template de bug report
- [.github/ISSUE_TEMPLATE/feature_request.md](./.github/ISSUE_TEMPLATE/feature_request.md) - Template de feature request

### Qualidade
- [lint/rules.md](./lint/rules.md) - Regras de código
- [VALIDATION_CHECKLIST.md](./VALIDATION_CHECKLIST.md) - Checklist de validação
- [tests/test_sample.py](./tests/test_sample.py) - Testes unitários

---

## 🗂️ Estrutura de Diretórios

### [data/](./data/) - Dados de Treinamento
```
data/
├── samples.jsonl           ← Pares (intent → code) para treino
├── licenses.csv            ← Licenças das dependências
└── schemas/
    └── intent.schema.json  ← Definição da DSL (JSON Schema)
```

**Arquivos importantes:**
- `samples.jsonl` - Adicione novos exemplos aqui
- `intent.schema.json` - Schema de validação

---

### [training/](./training/) - Pipeline de Treinamento
```
training/
├── sft_lora.py            ← Script principal de fine-tuning
├── templates/
│   ├── prompt_instructions.txt  ← System prompt
│   └── format_sample.py         ← Formatação de samples
└── reward/
    ├── build_telemetry.py       ← Coleta de métricas
    ├── train_reward.py          ← Treina reward model
    └── ppo_rlhf.py              ← Pipeline RLHF/PPO
```

**Como usar:**
1. Adicione samples em `data/samples.jsonl`
2. Execute: `python training/sft_lora.py`
3. Modelo salvo em: `out/sft/model/`

---

### [generator/](./generator/) - Gerador de Código
```
generator/
├── infer.py              ← Engine de inferência
├── cli.py                ← Interface CLI
├── api.py                ← REST API (FastAPI)
└── prompt_runtime.txt    ← Prompt do sistema (runtime)
```

**Como usar:**
```bash
# CLI
python generator/cli.py --intent example_intent.json --out output.tsx

# API
uvicorn generator.api:app --reload
curl -X POST http://localhost:8000/generate -d '{...}'
```

---

### [eval/](./eval/) - Sistema de Avaliação
```
eval/
├── runner.mjs              ← Playwright test runner
├── metrics.ts              ← Cálculo de métricas (FPS, std)
├── babellint.mjs           ← Linter AST customizado
├── report_aggregate.py     ← Agregação de resultados
└── examples/
    ├── index.html          ← HTML shell para testes
    ├── react_mount.tsx     ← Template React
    └── server.mjs          ← Dev server simples
```

**Como usar:**
```bash
node eval/runner.mjs
python eval/report_aggregate.py
```

---

### [docs/](./docs/) - Documentação Técnica
```
docs/
├── API.md              ← REST API, Python API, CLI reference
├── ARCHITECTURE.md     ← Design do sistema, fluxos, tech stack
└── DSL.md              ← Especificação completa da DSL
```

**Para desenvolvedores:**
- Leia `ARCHITECTURE.md` primeiro
- Consulte `DSL.md` para entender a linguagem
- Use `API.md` como referência

---

### [lint/](./lint/) - Configuração de Qualidade
```
lint/
├── .eslintrc.cjs    ← Config ESLint
├── .prettierrc      ← Config Prettier
└── rules.md         ← Regras de boas práticas AnimeJS
```

---

### [tests/](./tests/) - Testes
```
tests/
├── test_sample.py   ← Testes unitários
└── __init__.py
```

**Rodar testes:**
```bash
pytest tests/ -v
```

---

### [extensions/](./extensions/) - Extensões
```
extensions/
└── vscode/
    └── README.md    ← Placeholder para extensão VS Code
```

**Status:** Planejado (futuro)

---

## 🔧 Arquivos de Configuração

### Python
- [pyproject.toml](./pyproject.toml) - Metadados do projeto
- [requirements.txt](./requirements.txt) - Dependências
- [setup.py](./setup.py) - Instalação e entry points

### Node/TypeScript
- [package.json](./package.json) - Dependências e scripts
- [tsconfig.json](./tsconfig.json) - Config TypeScript

### Desenvolvimento
- [.gitignore](./.gitignore) - Arquivos ignorados pelo Git
- [.editorconfig](./.editorconfig) - Config do editor
- [Makefile](./Makefile) - Comandos úteis

### CI/CD
- [.github/workflows/ci.yml](./.github/workflows/ci.yml) - GitHub Actions

### Legal
- [LICENSE](./LICENSE) - MIT License

---

## 🎯 Casos de Uso Comuns

### 1. Gerar código de uma animação
```bash
# 1. Crie intent JSON
echo '{"targets": ".box", "sequence": [{"scale": [0,1], "duration": 500}]}' > my_intent.json

# 2. Gere código
python generator/cli.py --intent my_intent.json --target react_component --out MyAnim.tsx
```

### 2. Treinar modelo com novos dados
```bash
# 1. Adicione samples em data/samples.jsonl
echo '{"intent_json": {...}, "target": "react_component", "code": "..."}' >> data/samples.jsonl

# 2. Treine
python training/sft_lora.py
```

### 3. Avaliar performance de código
```bash
# 1. Execute eval
node eval/runner.mjs

# 2. Veja métricas
cat out/eval/*/metrics.json

# 3. Agregue resultados
python eval/report_aggregate.py
```

### 4. Validar intent antes de gerar
```bash
pip install jsonschema
python -c "
import json, jsonschema
schema = json.load(open('data/schemas/intent.schema.json'))
intent = json.load(open('my_intent.json'))
jsonschema.validate(intent, schema)
print('Intent válido!')
"
```

### 5. Iniciar API para integração
```bash
uvicorn generator.api:app --host 0.0.0.0 --port 8000
# Acesse: http://localhost:8000/docs
```

---

## 🗺️ Fluxos de Trabalho

### Workflow: Desenvolvimento
```
1. Fork/clone repositório
2. INSTALL.md → Instalar dependências
3. Criar branch: git checkout -b feature/minha-feature
4. Fazer mudanças
5. Testar: pytest tests/ -v
6. Commit: git commit -am "Add: feature"
7. Push e abrir PR
```

### Workflow: Adicionar Sample
```
1. Criar intent JSON válido (valide com schema)
2. Gerar código manualmente (ou com modelo existente)
3. Adicionar linha em data/samples.jsonl:
   {"intent_json": {...}, "target": "...", "code": "..."}
4. Validar: pytest tests/test_sample.py
5. Re-treinar modelo (opcional)
```

### Workflow: Treino Completo
```
1. Adicionar/curar samples em data/samples.jsonl
2. (Opcional) Ajustar hyperparams em training/sft_lora.py
3. Executar: python training/sft_lora.py
4. Aguardar treino (minutos/horas)
5. Modelo salvo em: out/sft/model/
6. Testar: python generator/cli.py --intent example_intent.json --out test.tsx
7. Avaliar: node eval/runner.mjs
```

### Workflow: RLHF (Futuro)
```
1. Gerar códigos com modelo SFT
2. Avaliar com Playwright: node eval/runner.mjs
3. Coletar métricas: python training/reward/build_telemetry.py
4. Treinar reward model: python training/reward/train_reward.py
5. Aplicar PPO: python training/reward/ppo_rlhf.py
6. Repetir ciclo
```

---

## 📖 Leitura por Persona

### 👨‍💻 Desenvolvedor Iniciante
1. [README.md](./README.md)
2. [INSTALL.md](./INSTALL.md)
3. [QUICKSTART.md](./QUICKSTART.md)
4. [docs/DSL.md](./docs/DSL.md)
5. Experimente: `example_intent.json`

### 🔬 Pesquisador ML
1. [PROJECT_SUMMARY.md](./PROJECT_SUMMARY.md)
2. [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md)
3. [training/sft_lora.py](./training/sft_lora.py)
4. [training/reward/](./training/reward/)
5. [data/samples.jsonl](./data/samples.jsonl)

### 🎨 Designer/Criativo
1. [QUICKSTART.md](./QUICKSTART.md)
2. [docs/DSL.md](./docs/DSL.md)
3. [example_intent.json](./example_intent.json)
4. [eval/examples/](./eval/examples/)

### 🛠️ DevOps/Integrador
1. [INSTALL.md](./INSTALL.md)
2. [docs/API.md](./docs/API.md)
3. [.github/workflows/ci.yml](./.github/workflows/ci.yml)
4. [Makefile](./Makefile)

### 🤝 Contribuidor
1. [CONTRIBUTING.md](./CONTRIBUTING.md)
2. [VALIDATION_CHECKLIST.md](./VALIDATION_CHECKLIST.md)
3. [tests/test_sample.py](./tests/test_sample.py)
4. [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md)

---

## 🔍 Busca Rápida

**Procurando por...?**

| O que | Onde encontrar |
|-------|----------------|
| Como instalar | [INSTALL.md](./INSTALL.md) |
| Começar rápido | [QUICKSTART.md](./QUICKSTART.md) |
| Usar API | [docs/API.md](./docs/API.md) |
| Sintaxe da DSL | [docs/DSL.md](./docs/DSL.md) |
| Arquitetura | [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md) |
| Contribuir | [CONTRIBUTING.md](./CONTRIBUTING.md) |
| Reportar bug | [.github/ISSUE_TEMPLATE/bug_report.md](./.github/ISSUE_TEMPLATE/bug_report.md) |
| Samples de treino | [data/samples.jsonl](./data/samples.jsonl) |
| Treinar modelo | [training/sft_lora.py](./training/sft_lora.py) |
| Gerar código | [generator/cli.py](./generator/cli.py) ou [generator/api.py](./generator/api.py) |
| Avaliar performance | [eval/runner.mjs](./eval/runner.mjs) |
| Testes | [tests/test_sample.py](./tests/test_sample.py) |
| Licença | [LICENSE](./LICENSE) |

---

## 🎯 Comandos Mais Usados

```bash
# Instalação
pip install -r requirements.txt && npm install

# Treinar
python training/sft_lora.py

# Gerar
python generator/cli.py --intent example_intent.json --out result.tsx

# API
uvicorn generator.api:app --reload

# Avaliar
node eval/runner.mjs && python eval/report_aggregate.py

# Testar
pytest tests/ -v

# Lint
node eval/babellint.mjs <file>

# Validar
python -m pytest tests/test_sample.py

# Limpar
make clean
```

---

## 📞 Links Externos

- **AnimeJS Docs**: https://animejs.com/documentation/
- **StarCoder2**: https://huggingface.co/bigcode/starcoder2-7b
- **Transformers**: https://huggingface.co/docs/transformers
- **PEFT (LoRA)**: https://huggingface.co/docs/peft
- **Playwright**: https://playwright.dev
- **FastAPI**: https://fastapi.tiangolo.com

---

## 🎉 Resumo

**Arquivos totais criados**: 57+  
**Linhas de código**: ~3500+  
**Documentação**: ~15,000 palavras  
**Status**: ✅ Projeto completo e funcional

**Próximo passo**: [INSTALL.md](./INSTALL.md) → [QUICKSTART.md](./QUICKSTART.md) → Comece a criar! 🚀

---

_Última atualização: 2025-01_
