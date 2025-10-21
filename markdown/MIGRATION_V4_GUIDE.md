# 🚀 Guia Completo de Migração para AnimeJS v4

## 📋 Sumário

1. [Por que Migrar](#por-que-migrar)
2. [Preparação](#preparação)
3. [Execução da Migração](#execução-da-migração)
4. [Pós-Migração](#pós-migração)
5. [Troubleshooting](#troubleshooting)
6. [Reverter Migração](#reverter-migração)

---

## 🎯 Por que Migrar?

### Vantagens do v4:

| Aspecto | v3 (Atual) | v4 (Novo) | Melhoria |
|---------|------------|-----------|----------|
| **API** | Monolítica | Modular | +Performance, +Tree-shaking |
| **Bundle Size** | ~50KB | ~30KB | -40% |
| **Exemplos Oficiais** | ❌ Incompatível | ✅ Compatível | +23 exemplos |
| **Features** | Básico | Avançado | SVG, Canvas, Physics |
| **Manutenção** | Ativa | Prioridade | +Suporte, +Updates |
| **TypeScript** | Parcial | Completo | +Type safety |

---

## 🛠️ Preparação

### 1. Verificar Pré-requisitos

```bash
# 1. Verificar se tem backup anterior
ls backups/

# 2. Verificar dataset atual
wc -l data/samples.jsonl
# Deve mostrar: 21 ou 27 samples

# 3. Verificar modelo treinado
ls out/sft/model/
# Deve existir e ter arquivos do modelo
```

### 2. Entender as Mudanças

#### Import (Obrigatório)
```javascript
// ❌ v3 - NÃO FUNCIONA MAIS
import anime from 'animejs'

// ✅ v4 - USE ESTE
import { animate, createTimeline, stagger } from 'animejs'
```

#### Animação Básica
```javascript
// ❌ v3
anime({
  targets: '.element',
  translateX: [0, 100],
  duration: 800,
  easing: 'easeOutQuad'
})

// ✅ v4
animate('.element', {
  translateX: [0, 100],
  duration: 800,
  ease: 'out(2)'  // Note: ease sem aspas, out() é função
})
```

#### Timeline
```javascript
// ❌ v3
const tl = anime.timeline()
tl.add({ targets: '.el', opacity: [0, 1] })

// ✅ v4
const tl = createTimeline()
tl.add('.el', { opacity: [0, 1] })
```

#### Stagger
```javascript
// ❌ v3
anime({
  targets: '.items',
  translateY: [-20, 0],
  delay: anime.stagger(100)
})

// ✅ v4
animate('.items', {
  translateY: [-20, 0]
}, stagger(100))  // Stagger é 3º parâmetro
```

#### Easing
```javascript
// ❌ v3
easing: 'easeOutQuad'
easing: 'easeOutCubic'
easing: 'easeOutExpo'
easing: 'easeInOutQuad'
easing: 'easeOutBounce'
easing: 'easeOutElastic(1, .8)'

// ✅ v4 (nova sintaxe funcional)
ease: 'out(2)'        // equivalente a easeOutQuad
ease: 'out(3)'        // equivalente a easeOutCubic
ease: 'out(4)'        // equivalente a easeOutExpo
ease: 'inOut(2)'      // equivalente a easeInOutQuad
ease: 'bounce'        // equivalente a easeOutBounce
ease: 'elastic(1, .8)' // equivalente a easeOutElastic
```

---

## ⚡ Execução da Migração

### Método Automático (Recomendado) ⭐

```bash
# Navegar para pasta do projeto
cd c:\Users\Lguimaraes\Downloads\Machine_Learning\animejs-gen

# Executar script de migração
python tools/migrate_to_v4.py
```

**O que o script faz:**
1. ✅ Cria backup automático de v3 em `backups/v3_backup_YYYYMMDD_HHMMSS/`
2. ✅ Substitui `generator/prompt_runtime.txt` com v4
3. ✅ Substitui `data/samples.jsonl` com samples v4 (10 samples)
4. ✅ Cria `config_v4.json` com configurações
5. ✅ Gera `README_V4.md` com documentação

**Output esperado:**
```
============================================================
Migração para AnimeJS v4
============================================================

📂 Backup será salvo em: backups/v3_backup_20251019_213000

1️⃣  Fazendo backup do prompt v3...
   ✅ Backup: backups/v3_backup_20251019_213000/prompt_runtime_v3.txt

2️⃣  Fazendo backup do dataset v3...
   ✅ Backup: backups/v3_backup_20251019_213000/samples_v3.jsonl (27 samples)

3️⃣  Atualizando prompt do sistema para v4...
   ✅ generator/prompt_runtime.txt atualizado com API v4

4️⃣  Atualizando dataset de treinamento para v4...
   ✅ data/samples.jsonl atualizado com 10 samples v4

5️⃣  Criando arquivo de configuração v4...
   ✅ config_v4.json criado

6️⃣  Atualizando documentação...
   ✅ README_V4.md criado

============================================================
✅ Migração Concluída com Sucesso!
============================================================
```

---

## 🎓 Pós-Migração

### 1. Re-treinar Modelo com Samples v4

```bash
# IMPORTANTE: Modelo v3 NÃO entende sintaxe v4
# Você DEVE re-treinar!

python training/sft_lora.py
```

**Tempo**: ~15-20 minutos  
**Output esperado**:
```
Carregando samples...
Total de samples: 10
GPU disponivel: True

============================================================
Iniciando treino...
============================================================
Epoch 1/3 ... loss: 2.5XX ✅
Epoch 2/3 ... loss: 1.9XX ✅
Epoch 3/3 ... loss: 1.5XX ✅

TREINO CONCLUIDO COM SUCESSO!
```

### 2. Testar Geração v4

```bash
# Criar intent de teste v4
cat > test_v4_intent.json << 'EOF'
{
  "targets": ".fade-in",
  "sequence": [{
    "opacity": [0, 1],
    "translateY": [-20, 0],
    "duration": 800
  }],
  "meta": {
    "description": "Fade in with slide",
    "tags": ["fade", "slide"]
  }
}
EOF

# Gerar código
python generator/cli.py --intent test_v4_intent.json --out test_v4.tsx
```

**Código esperado (v4)**:
```typescript
import { useEffect, useRef } from 'react'
import { animate } from 'animejs'

export default function FadeIn() {
  const ref = useRef<HTMLDivElement>(null)
  
  useEffect(() => {
    if (!ref.current) return
    const anim = animate(ref.current.querySelectorAll('.fade-in'), {
      opacity: [0, 1],
      translateY: [-20, 0],
      duration: 800,
      ease: 'out(3)'
    })
    return () => anim.pause()
  }, [])
  
  return <div ref={ref}>...</div>
}
```

**✅ Sinais de sucesso:**
- `import { animate } from 'animejs'` (não `import anime`)
- `animate('.element', {...})` (não `anime({targets: ...})`)
- `ease: 'out(3)'` (não `easing: 'easeOutCubic'`)

### 3. Executar Pipeline RLHF

```powershell
# Criar novos intents v4 (opcional)
# ... adicione intents variados

# Executar pipeline
.\rlhf_pipeline.ps1
```

**Resultado esperado:**
- Dataset cresce com código v4
- Modelo melhora com técnicas v4
- Score sobe >0.75

---

## 🐛 Troubleshooting

### Problema 1: Código v3 Ainda é Gerado

**Sintoma:**
```javascript
import anime from 'animejs'  // ❌ v3
anime({ targets: '.el', ... })
```

**Solução:**
```bash
# 1. Verificar se migração foi aplicada
cat generator/prompt_runtime.txt | grep "animate("
# Deve mostrar "animate()" não "anime()"

# 2. Se ainda v3, re-migrar
python tools/migrate_to_v4.py

# 3. Re-treinar obrigatoriamente
python training/sft_lora.py
```

---

### Problema 2: Modelo Gera Sintaxe Mista

**Sintoma:**
```javascript
import { animate } from 'animejs'  // ✅ v4
anime({ targets: '.el', ... })  // ❌ v3
```

**Causa**: Dataset tem mistura de v3 e v4

**Solução:**
```bash
# 1. Limpar dataset v3
rm data/samples.jsonl

# 2. Usar apenas samples v4
cp data/samples_v4.jsonl data/samples.jsonl

# 3. Re-treinar do zero
python training/sft_lora.py
```

---

### Problema 3: Erro "animate is not defined"

**Sintoma**: Runtime error no browser

**Causa**: AnimeJS v4 não está instalado no projeto front-end

**Solução:**
```bash
# No projeto React/Next.js onde vai rodar o código
npm install animejs@latest

# Ou
pnpm add animejs@latest
```

---

## 🔙 Reverter Migração

Se precisar voltar para v3:

```bash
# 1. Encontrar backup
ls backups/
# Exemplo: v3_backup_20251019_213000

# 2. Restaurar prompt v3
cp backups/v3_backup_20251019_213000/prompt_runtime_v3.txt generator/prompt_runtime.txt

# 3. Restaurar dataset v3
cp backups/v3_backup_20251019_213000/samples_v3.jsonl data/samples.jsonl

# 4. Re-treinar com v3
python training/sft_lora.py

# 5. Remover config v4
rm config_v4.json
rm README_V4.md
```

---

## 📊 Checklist de Migração

### Antes de Migrar
- [ ] Dataset v3 tem backup
- [ ] Modelo v3 funciona
- [ ] Entendeu mudanças de API

### Durante Migração
- [ ] Executou `python tools/migrate_to_v4.py`
- [ ] Backup criado em `backups/`
- [ ] Prompt atualizado
- [ ] Dataset atualizado

### Depois de Migrar
- [ ] Re-treinou modelo: `python training/sft_lora.py`
- [ ] Testou geração: código tem `import { animate }`
- [ ] Executou RLHF: `.\rlhf_pipeline.ps1`
- [ ] Código gerado usa sintaxe v4

---

## 🎯 Próximos Passos

1. **Expandir Dataset v4**
   - Adicionar mais samples inspirados em exemplos oficiais
   - Cobrir casos avançados (SVG, Canvas, Physics)

2. **Criar Intents v4**
   - Converter intents v3 existentes
   - Criar novos com features v4

3. **RLHF Contínuo**
   - Executar pipeline várias vezes
   - Coletar telemetria com código v4
   - Crescer dataset organicamente

4. **Documentação**
   - Criar exemplos de uso v4
   - Documentar padrões comuns
   - Guias de migração para usuários

---

## 📚 Recursos

- [AnimeJS v4 Docs](https://animejs.com)
- [Migration Guide Oficial](https://animejs.com/documentation/v4/migration)
- [Exemplos Oficiais v4](https://animejs.com/documentation/v4/examples)
- [GitHub Issues](https://github.com/juliangarnier/anime/issues)

---

## ✅ Resumo Executivo

| Ação | Comando | Duração |
|------|---------|---------|
| **Migrar** | `python tools/migrate_to_v4.py` | 1 min |
| **Re-treinar** | `python training/sft_lora.py` | 15-20 min |
| **Testar** | `python generator/cli.py --intent test.json` | 1 min |
| **RLHF** | `.\rlhf_pipeline.ps1` | 20-30 min |

**Total**: ~40 minutos para migração completa

**Resultado**: Modelo treinado com API v4, compatível com 23+ exemplos oficiais, pronto para produção.

---

**Data de criação**: 2025-10-19  
**Versão**: 1.0  
**Autor**: Sistema de Migração Automática
