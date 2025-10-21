# ✅ Project Validation Checklist

Use esta checklist para validar que o projeto **animejs-gen** foi criado corretamente.

---

## 📁 Estrutura de Arquivos

### Root Level
- [x] README.md
- [x] QUICKSTART.md
- [x] CONTRIBUTING.md
- [x] CHANGELOG.md
- [x] LICENSE
- [x] INSTALL.md
- [x] PROJECT_SUMMARY.md
- [x] VALIDATION_CHECKLIST.md (este arquivo)
- [x] .gitignore
- [x] .editorconfig
- [x] Makefile
- [x] package.json
- [x] pyproject.toml
- [x] requirements.txt
- [x] setup.py
- [x] tsconfig.json
- [x] example_intent.json

### data/
- [x] data/samples.jsonl
- [x] data/licenses.csv
- [x] data/schemas/intent.schema.json

### training/
- [x] training/__init__.py
- [x] training/sft_lora.py
- [x] training/templates/__init__.py
- [x] training/templates/prompt_instructions.txt
- [x] training/templates/format_sample.py
- [x] training/reward/__init__.py
- [x] training/reward/build_telemetry.py
- [x] training/reward/train_reward.py
- [x] training/reward/ppo_rlhf.py

### generator/
- [x] generator/__init__.py
- [x] generator/infer.py
- [x] generator/cli.py
- [x] generator/api.py
- [x] generator/prompt_runtime.txt

### eval/
- [x] eval/runner.mjs
- [x] eval/metrics.ts
- [x] eval/babellint.mjs
- [x] eval/report_aggregate.py
- [x] eval/examples/index.html
- [x] eval/examples/react_mount.tsx
- [x] eval/examples/server.mjs

### lint/
- [x] lint/.eslintrc.cjs
- [x] lint/.prettierrc
- [x] lint/rules.md

### docs/
- [x] docs/API.md
- [x] docs/ARCHITECTURE.md
- [x] docs/DSL.md

### extensions/
- [x] extensions/vscode/README.md

### tests/
- [x] tests/__init__.py
- [x] tests/test_sample.py

### .github/
- [x] .github/workflows/ci.yml
- [x] .github/ISSUE_TEMPLATE/bug_report.md
- [x] .github/ISSUE_TEMPLATE/feature_request.md

---

## 🔍 Validação de Conteúdo

### 1. Schemas e Dados

```bash
# Valida schema JSON
python -c "
import json
schema = json.load(open('data/schemas/intent.schema.json'))
assert schema['title'] == 'AnimeIntent'
assert 'targets' in schema['properties']
assert 'sequence' in schema['properties']
print('✅ Schema válido')
"

# Valida samples.jsonl
python -c "
import json
with open('data/samples.jsonl', 'r') as f:
    samples = [json.loads(line) for line in f]
    assert len(samples) >= 1
    for s in samples:
        assert 'intent_json' in s
        assert 'target' in s
        assert 'code' in s
print(f'✅ {len(samples)} samples válidos')
"

# Valida example_intent.json
python -c "
import json
intent = json.load(open('example_intent.json'))
assert 'targets' in intent
assert 'sequence' in intent
assert isinstance(intent['sequence'], list)
print('✅ Example intent válido')
"
```

### 2. Módulos Python

```bash
# Testa imports
python -c "from training.sft_lora import main; print('✅ training.sft_lora')"
python -c "from training.templates.format_sample import format_input; print('✅ training.templates')"
python -c "from generator.infer import generate_code; print('✅ generator.infer')"
python -c "from generator.cli import p; print('✅ generator.cli')"
python -c "from generator.api import app; print('✅ generator.api')"
```

### 3. Estrutura Node

```bash
# Valida package.json
node -e "
const pkg = require('./package.json');
console.assert(pkg.type === 'module', 'type deve ser module');
console.assert('dependencies' in pkg, 'dependencies ausente');
console.log('✅ package.json válido');
"

# Valida tsconfig.json
node -e "
const ts = require('./tsconfig.json');
console.assert(ts.compilerOptions.target === 'ES2020');
console.log('✅ tsconfig.json válido');
"
```

### 4. Documentação

```bash
# Verifica que docs existem e não estão vazios
for doc in README.md QUICKSTART.md CONTRIBUTING.md docs/*.md; do
  if [ ! -s "$doc" ]; then
    echo "❌ $doc está vazio ou não existe"
    exit 1
  fi
done
echo "✅ Toda documentação presente"
```

---

## 🧪 Testes Funcionais

### 1. Schema Validation

```bash
# Instale jsonschema se necessário
pip install jsonschema

# Valida example contra schema
python -c "
import json, jsonschema
schema = json.load(open('data/schemas/intent.schema.json'))
intent = json.load(open('example_intent.json'))
jsonschema.validate(intent, schema)
print('✅ Validação de schema OK')
"
```

### 2. Template Rendering

```bash
python -c "
import json
from training.templates.format_sample import format_input
intent = {'targets': '.test', 'sequence': []}
result = format_input(json.dumps(intent), 'react_component')
assert '[INSTRUÇÕES]' in result
assert '[INTENT_JSON]' in result
assert '[TARGET]' in result
print('✅ Template rendering OK')
"
```

### 3. Pytest

```bash
# Rode testes unitários
pytest tests/ -v
# Esperado: todos passam
```

---

## 📦 Verificação de Dependências

### Python

```bash
pip list | grep -E "transformers|torch|peft|fastapi|datasets|accelerate|trl"
# Deve listar todas as dependências principais
```

### Node

```bash
npm list --depth=0
# Deve listar: playwright, @babel/parser, @babel/traverse
```

---

## 🎯 Testes de Integração

### 1. CLI (sem modelo)

```bash
# Deve falhar mas mostrar erro claro
python generator/cli.py --intent example_intent.json --target react_component --out test.tsx 2>&1 | grep -E "model|MODEL_DIR"
# Esperado: erro sobre modelo não encontrado
```

### 2. API (sem modelo)

```bash
# Inicie API
uvicorn generator.api:app --host 127.0.0.1 --port 8765 &
API_PID=$!
sleep 2

# Teste endpoint
curl -s http://127.0.0.1:8765/docs | grep "FastAPI"
# Esperado: HTML com "FastAPI"

# Pare API
kill $API_PID
echo "✅ API responde"
```

### 3. Eval Runner (sem código)

```bash
# Teste estrutura do runner
node -e "console.log('✅ Node ESM funciona')" 
# Se falhar, há problema no Node
```

---

## 🔒 Segurança e Qualidade

### 1. Não há secrets hardcoded

```bash
grep -r "sk-\|api_key\|password\|secret" --exclude-dir=node_modules --exclude-dir=.venv . || echo "✅ Nenhum secret encontrado"
```

### 2. Arquivos .gitignore

```bash
cat .gitignore | grep -E "\.venv|node_modules|out/|__pycache__" && echo "✅ .gitignore configurado"
```

### 3. License presente

```bash
grep -q "MIT License" LICENSE && echo "✅ Licença MIT presente"
```

---

## 📊 Métricas de Completude

| Categoria | Arquivos Esperados | Status |
|-----------|-------------------|--------|
| Root Docs | 9 | ✅ |
| Data | 3 | ✅ |
| Training | 9 | ✅ |
| Generator | 5 | ✅ |
| Eval | 7 | ✅ |
| Lint | 3 | ✅ |
| Docs | 3 | ✅ |
| Tests | 2 | ✅ |
| GitHub | 3 | ✅ |
| Config | 7 | ✅ |

**Total**: 51 arquivos essenciais ✅

---

## ✅ Checklist Final

Execute todos os comandos acima e marque:

- [ ] Estrutura de arquivos completa (51 arquivos)
- [ ] Schemas JSON válidos
- [ ] Samples JSONL válidos
- [ ] Módulos Python importam sem erro
- [ ] package.json e tsconfig.json válidos
- [ ] Documentação presente e não-vazia
- [ ] Testes pytest rodam
- [ ] Dependências listadas corretamente
- [ ] Nenhum secret hardcoded
- [ ] .gitignore configurado
- [ ] Licença MIT presente

---

## 🚀 Próximo Passo

Se todos os checks passaram:

```bash
echo "✅ PROJETO VALIDADO COM SUCESSO!"
echo "Próximos passos:"
echo "1. Leia INSTALL.md para instalar dependências"
echo "2. Leia QUICKSTART.md para começar a usar"
echo "3. Adicione mais samples em data/samples.jsonl"
echo "4. Treine o modelo com: python training/sft_lora.py"
```

Se algum check falhou:
- Revise o arquivo correspondente
- Consulte a documentação
- Abra uma issue se necessário

---

**Data de Validação**: ___________  
**Validado por**: ___________  
**Status**: ✅ COMPLETO
