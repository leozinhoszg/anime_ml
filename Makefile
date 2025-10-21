.PHONY: install train generate eval clean help

help:
	@echo "animejs-gen - Makefile"
	@echo ""
	@echo "Comandos disponíveis:"
	@echo "  make install    - Instala dependências Python e Node"
	@echo "  make train      - Treina modelo SFT (13 samples)"
	@echo "  make generate   - Gera código de exemplo"
	@echo "  make eval       - Avalia código gerado"
	@echo "  make api        - Inicia API REST"
	@echo "  make lint       - Roda linter"
	@echo "  make clean      - Remove arquivos temporários"
	@echo "  make test       - Roda testes"
	@echo "  make info       - Info sobre o dataset"

install:
	pip install -r requirements.txt
	npm install
	npx playwright install

train:
	@echo "Iniciando treino com 13 samples..."
	python training/sft_lora.py
	@echo "✅ Modelo treinado em out/sft/model/"

generate:
	python generator/cli.py --intent example_intent.json --target react_component --out output.tsx
	@echo "Código gerado em output.tsx"

eval:
	node eval/runner.mjs
	python eval/report_aggregate.py

api:
	uvicorn generator.api:app --reload --port 8000

lint:
	node eval/babellint.mjs
	npx eslint eval/*.mjs
	python -m flake8 training/ generator/ --max-line-length=120

clean:
	rm -rf out/
	rm -rf __pycache__/
	rm -rf **/__pycache__/
	rm -rf *.egg-info/
	rm -rf node_modules/.cache/
	rm -rf .pytest_cache/
	find . -name "*.pyc" -delete
	find . -name "*.pyo" -delete
	find . -name "*~" -delete

test:
	@echo "Rodando testes..."
	pytest tests/ -v

info:
	@echo "=== Dataset Info ==="
	@python -c "import json; samples = [json.loads(l) for l in open('data/samples.jsonl')]; print(f'Total samples: {len(samples)}'); react = sum(1 for s in samples if s['target'] == 'react_component'); html = len(samples) - react; print(f'React: {react}, HTML: {html}')"
	@echo ""
	@echo "Ver detalhes: cat TRAINING_DATA_INFO.md"
