# Contribuindo para animejs-gen

Obrigado por considerar contribuir! 🎉

## Como Contribuir

### 1. Reportar Bugs
Abra uma issue descrevendo:
- O que você esperava
- O que aconteceu
- Passos para reproduzir
- Ambiente (OS, Python/Node version)

### 2. Sugerir Features
Abra uma issue com:
- Descrição da feature
- Caso de uso
- Exemplos se possível

### 3. Contribuir Código

#### Setup
```bash
git clone <seu-fork>
cd animejs-gen
python -m venv .venv
source .venv/bin/activate  # ou .venv\Scripts\activate no Windows
pip install -r requirements.txt
npm install
```

#### Workflow
1. Crie uma branch: `git checkout -b feature/minha-feature`
2. Faça suas mudanças
3. Teste localmente
4. Commit: `git commit -am 'Add: descrição da feature'`
5. Push: `git push origin feature/minha-feature`
6. Abra um Pull Request

#### Padrões de Código

**Python**
- Siga PEP 8
- Use type hints onde possível
- Docstrings para funções públicas

**JavaScript/TypeScript**
- Use ESLint + Prettier (configs em `lint/`)
- Prefira `const` e arrow functions
- TypeScript para código React

**Commits**
Use prefixos:
- `Add:` nova funcionalidade
- `Fix:` correção de bug
- `Refactor:` refatoração sem mudar comportamento
- `Docs:` documentação
- `Test:` testes

### 4. Adicionar Samples de Treinamento

Edite `data/samples.jsonl`:

```jsonl
{"intent_json": {...}, "target": "react_component", "code": "..."}
```

**Critérios:**
- Código deve ser funcional e seguir `lint/rules.md`
- Intent deve ser válido segundo `data/schemas/intent.schema.json`
- Prefira exemplos diversos (diferentes animações, targets, easings)

### 5. Melhorar Documentação

- README.md: visão geral e instalação
- QUICKSTART.md: tutorial rápido
- Código: docstrings e comentários

### 6. Testes

```bash
# Python (adicione testes em tests/)
pytest

# Node (adicione testes em eval/)
npm test
```

## Revisão de Pull Requests

Procuramos:
- ✅ Código funcional e testado
- ✅ Documentação atualizada
- ✅ Segue padrões do projeto
- ✅ Sem breaking changes (ou justificados)

## Código de Conduta

- Seja respeitoso
- Foque em feedback construtivo
- Assuma boa intenção

## Áreas para Contribuição

### Prioridade Alta
- [ ] Mais samples de qualidade em `data/samples.jsonl`
- [ ] Testes automatizados
- [ ] Documentação de APIs

### Prioridade Média
- [ ] Suporte a Vue/Svelte
- [ ] Reward model funcional
- [ ] Extensão VS Code
- [ ] Playground web

### Ideias Avançadas
- [ ] Suporte a SVG/Canvas
- [ ] Multi-target (mobile, web, desktop)
- [ ] Auto-generate from video/GIF
- [ ] Animação 3D (Three.js)

## Dúvidas?

Abra uma issue com a tag `question` ou entre em contato.

---

**Obrigado por contribuir!** 🚀
