# 🔧 Installation Guide

Guia detalhado de instalação do **animejs-gen** para diferentes ambientes.

---

## Pré-requisitos

### Obrigatórios
- **Python**: 3.10 ou superior
- **Node.js**: 18 ou superior
- **npm/pnpm/yarn**: Gerenciador de pacotes Node

### Recomendados
- **GPU**: NVIDIA com CUDA 11.8+ (para treino)
- **RAM**: 16GB+ (8GB mínimo)
- **Disco**: 10GB+ livre

---

## Instalação Padrão

### Windows

```powershell
# 1. Clone/navegue até o diretório
cd C:\Users\...\animejs-gen

# 2. Crie ambiente virtual Python
python -m venv .venv
.venv\Scripts\activate

# 3. Instale dependências Python
pip install --upgrade pip
pip install -r requirements.txt

# 4. Instale dependências Node
npm install

# 5. Instale browsers Playwright
npx playwright install
```

### Linux/macOS

```bash
# 1. Navegue até o diretório
cd ~/animejs-gen

# 2. Crie ambiente virtual Python
python3 -m venv .venv
source .venv/bin/activate

# 3. Instale dependências Python
pip install --upgrade pip
pip install -r requirements.txt

# 4. Instale dependências Node
npm install

# 5. Instale browsers Playwright
npx playwright install
```

---

## Instalação via pip (Modo Desenvolvimento)

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/animejs-gen.git
cd animejs-gen

# Instale em modo editável
pip install -e .

# Instale dependências Node
npm install
```

---

## Instalação com Conda (Alternativa)

```bash
# Crie ambiente conda
conda create -n animejs-gen python=3.10
conda activate animejs-gen

# Instale PyTorch (com CUDA se disponível)
conda install pytorch torchvision torchaudio pytorch-cuda=11.8 -c pytorch -c nvidia

# Instale outras dependências
pip install transformers accelerate datasets peft trl fastapi uvicorn

# Instale Node deps
npm install
```

---

## Verificação da Instalação

### Python

```bash
# Ative o ambiente
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate      # Windows

# Teste imports
python -c "import transformers; print(f'Transformers: {transformers.__version__}')"
python -c "import torch; print(f'PyTorch: {torch.__version__}')"
python -c "import peft; print(f'PEFT: {peft.__version__}')"
python -c "from generator.infer import generate_code; print('Generator: OK')"
python -c "from training.sft_lora import main; print('Training: OK')"
```

### Node

```bash
# Teste Node
node --version  # Deve ser 18+
npm --version

# Teste imports
node -e "console.log('Node OK')"
node -e "import('playwright').then(() => console.log('Playwright OK'))"
```

### GPU (Opcional)

```bash
# Verifique CUDA
python -c "import torch; print(f'CUDA disponível: {torch.cuda.is_available()}')"
python -c "import torch; print(f'GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else "N/A"}')"
```

---

## Testes Rápidos

```bash
# 1. Teste schema
python -c "import json; json.load(open('data/schemas/intent.schema.json')); print('Schema: OK')"

# 2. Teste samples
python -c "import json; list(json.loads(l) for l in open('data/samples.jsonl')); print('Samples: OK')"

# 3. Teste example
python -c "import json; json.load(open('example_intent.json')); print('Example: OK')"

# 4. Rode testes unitários
pytest tests/ -v
```

---

## Problemas Comuns

### Python não encontrado

**Windows:**
- Baixe de https://python.org
- Marque "Add Python to PATH" no instalador

**Linux:**
```bash
sudo apt update
sudo apt install python3.10 python3.10-venv
```

**macOS:**
```bash
brew install python@3.10
```

---

### Node não encontrado

**Windows:**
- Baixe de https://nodejs.org

**Linux:**
```bash
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs
```

**macOS:**
```bash
brew install node@18
```

---

### Erro: "No module named 'torch'"

```bash
# CPU only
pip install torch --index-url https://download.pytorch.org/whl/cpu

# CUDA 11.8
pip install torch --index-url https://download.pytorch.org/whl/cu118

# CUDA 12.1
pip install torch --index-url https://download.pytorch.org/whl/cu121
```

---

### Erro: "playwright install failed"

```bash
# Instale dependências do sistema (Linux)
sudo apt install libglib2.0-0 libnss3 libnspr4 libdbus-1-3 \
  libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 libxkbcommon0 \
  libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libpango-1.0-0 \
  libcairo2 libasound2

# Reinstale Playwright
npx playwright install --with-deps
```

---

### GPU Out of Memory

Edite `training/sft_lora.py`:

```python
args = TrainingArguments(
    per_device_train_batch_size=1,  # Era 2, reduza para 1
    gradient_accumulation_steps=16,  # Era 8, aumente para 16
    fp16=True,  # Use mixed precision
)
```

Ou use CPU:
```python
model = AutoModelForCausalLM.from_pretrained(BASE_MODEL, device_map='cpu')
```

---

### Permission Denied (Linux/Mac)

```bash
# Dê permissão de execução aos scripts
chmod +x training/*.py
chmod +x generator/*.py
chmod +x eval/*.mjs
```

---

## Instalação Mínima (Sem Treino)

Se você só quer gerar código com modelo pré-treinado:

```bash
# Instale apenas o gerador
pip install transformers torch fastapi uvicorn
npm install  # Para eval apenas

# Baixe modelo pré-treinado (quando disponível)
# huggingface-cli download seu-org/animejs-gen-model --local-dir out/sft/model
```

---

## Desinstalação

```bash
# Remova ambiente virtual
rm -rf .venv/  # Linux/Mac
rmdir /s .venv  # Windows

# Remova node_modules
rm -rf node_modules/

# Remova outputs
rm -rf out/

# (Opcional) Remova o diretório completo
cd ..
rm -rf animejs-gen/
```

---

## Próximos Passos

Após instalação bem-sucedida:

1. ✅ Leia o [QUICKSTART.md](./QUICKSTART.md)
2. ✅ Teste com [example_intent.json](./example_intent.json)
3. ✅ Explore a [documentação](./docs/)
4. ✅ Contribua! [CONTRIBUTING.md](./CONTRIBUTING.md)

---

## Suporte

**Issues**: Abra uma issue no GitHub com:
- Sistema operacional
- Versões (Python, Node, GPU)
- Mensagem de erro completa
- Steps para reproduzir

**Logs úteis:**
```bash
python --version
node --version
pip list | grep -E "torch|transformers|peft"
npm list --depth=0
```

---

**Instalação concluída?** Vá para [QUICKSTART.md](./QUICKSTART.md) 🚀
