# 🎯 Guia Definitivo: Intents de Alta Qualidade

## 📊 O Que Determina o Score de um Intent

### Fatores que Aumentam o Score

| Fator | Score | Exemplo |
|-------|-------|---------|
| **Clareza** | +0.15 | 2-3 propriedades máximo |
| **Padrão Comum** | +0.20 | fade + slide (muito usado) |
| **Valores Realistas** | +0.10 | translateX: 100 (não 9999) |
| **Metadados** | +0.05 | description clara |
| **Simplicidade** | +0.15 | Uma animação, não 5 |

**Score ideal**: 0.75-0.90

---

## ✅ Anatomia de um Intent Perfeito

```json
{
  "targets": ".card",              // ✅ Selector CSS semântico
  "sequence": [{                   // ✅ Array de steps
    "translateY": [-20, 0],        // ✅ 2-3 propriedades
    "opacity": [0, 1],
    "duration": 800,               // ✅ 600-1000ms
    "easing": "easeOutCubic"       // ✅ Easing comum
  }],
  "stagger": {                     // ⚠️  Opcional
    "each": 100,
    "from": "first"
  },
  "meta": {                        // ✅ Sempre inclua
    "description": "Card fade in with slide up",
    "tags": ["entrance", "fade", "slide", "card"]
  }
}
```

**Score esperado**: 0.85+

---

## 🏆 Exemplos: Ruim vs Bom

### ❌ RUIM (Score ~0.40)

```json
{
  "targets": ".thing",
  "sequence": [{
    "translateX": [0, 9999],      // ❌ Valor absurdo
    "translateY": [0, 5000],
    "rotate": [0, 720],
    "scale": [1, 50],
    "skewX": [0, 90],
    "opacity": [0, 0.3],
    "duration": 50                 // ❌ Muito rápido
  }]
}
```

**Problemas:**
- Muitas propriedades (6)
- Valores irrealistas
- Duration muito curto
- Sem meta
- Selector genérico

---

### ✅ BOM (Score ~0.85)

```json
{
  "targets": ".card",
  "sequence": [{
    "translateY": [-20, 0],        // ✅ Valor realista
    "opacity": [0, 1],             // ✅ Padrão comum
    "duration": 800,               // ✅ Duration adequado
    "easing": "easeOutCubic"       // ✅ Easing padrão
  }],
  "meta": {
    "description": "Card entrance with fade and slide",
    "tags": ["entrance", "fade", "slide", "card"]
  }
}
```

**Por quê é bom:**
- 2 propriedades (simples)
- Valores realistas (-20px, 800ms)
- Padrão comum (fade + slide)
- Meta descritivo
- Selector semântico

---

## 🚀 Estratégias para Aprendizado Rápido

### Estratégia 1: Progressão Gradual (RECOMENDADA) ⭐⭐⭐⭐⭐

#### Fase 1: Básico (5 intents)
```
fade_01_intent.json       → Fade puro
slide_01_intent.json      → Slide puro
scale_01_intent.json      → Scale puro
rotate_01_intent.json     → Rotate puro
fade_slide_01_intent.json → Fade + Slide
```

**Execute RLHF:** Dataset 10 → 15, Score 0.70 → 0.75

---

#### Fase 2: Variações (10 intents)
```
fade_02_intent.json → Fade + Slide up
fade_03_intent.json → Fade + Slide down
fade_04_intent.json → Fade + Scale
slide_02_intent.json → Slide left
slide_03_intent.json → Slide right
...
```

**Execute RLHF:** Dataset 15 → 25, Score 0.75 → 0.82

---

#### Fase 3: Stagger (5 intents)
```
stagger_fade_intent.json
stagger_slide_intent.json
stagger_scale_intent.json
...
```

**Execute RLHF:** Dataset 25 → 30, Score 0.82 → 0.88

---

### Estratégia 2: Padrões Repetidos ⭐⭐⭐⭐

Crie 3-5 variações do MESMO padrão:

```json
// Variação 1: Card
{
  "targets": ".card",
  "sequence": [{"translateY": [-20, 0], "opacity": [0, 1]}]
}

// Variação 2: Modal (mesmo padrão)
{
  "targets": ".modal",
  "sequence": [{"translateY": [-20, 0], "opacity": [0, 1]}]
}

// Variação 3: Item (mesmo padrão)
{
  "targets": ".item",
  "sequence": [{"translateY": [-20, 0], "opacity": [0, 1]}]
}
```

**Por quê funciona:**
- Modelo vê padrão repetido
- Aprende mais rápido
- Score sobe mais

---

### Estratégia 3: Gerador Automático ⭐⭐⭐⭐⭐

Use o script:

```bash
python tools/generate_intent_variations.py
```

**Gera 15 intents automaticamente:**
- 5 variações de fade
- 4 variações de stagger
- 3 variações de hover
- 3 variações de exit

**Depois:**
```bash
.\rlhf_pipeline.ps1
```

Dataset: 10 → 25+ samples em uma execução!

---

## 📐 Valores Recomendados

### TranslateX/Y
```json
"translateX": [-100, 0]   // ✅ -200 a 200
"translateX": [0, 50]     // ✅ Pequeno
"translateX": [0, 9999]   // ❌ Absurdo
```

### Scale
```json
"scale": [0, 1]           // ✅ Entrada
"scale": [1, 1.1]         // ✅ Hover
"scale": [0.8, 1]         // ✅ Bounce
"scale": [1, 100]         // ❌ Absurdo
```

### Rotate
```json
"rotate": [0, 360]        // ✅ Rotação completa
"rotate": [0, 90]         // ✅ 90 graus
"rotate": [-10, 10]       // ✅ Wiggle
"rotate": [0, 7200]       // ❌ Absurdo
```

### Duration
```json
"duration": 600           // ✅ Rápido
"duration": 800           // ✅ Médio (ideal)
"duration": 1200          // ✅ Lento
"duration": 50            // ❌ Muito rápido
"duration": 10000         // ❌ Muito lento
```

### Opacity
```json
"opacity": [0, 1]         // ✅ Fade in
"opacity": [1, 0]         // ✅ Fade out
"opacity": [0.5, 1]       // ✅ Semi-transparent
```

---

## 🎨 Templates Prontos

### Template 1: Entrance Animation
```json
{
  "targets": ".SELECTOR",
  "sequence": [{
    "translateY": [-20, 0],
    "opacity": [0, 1],
    "duration": 800,
    "easing": "easeOutCubic"
  }],
  "meta": {
    "description": "DESCRIPTION",
    "tags": ["entrance", "fade", "slide"]
  }
}
```

### Template 2: Hover Effect
```json
{
  "targets": ".SELECTOR",
  "sequence": [{
    "scale": [1, 1.1],
    "duration": 300,
    "easing": "easeOutQuad"
  }],
  "meta": {
    "description": "DESCRIPTION",
    "tags": ["hover", "scale", "interactive"]
  }
}
```

### Template 3: Stagger List
```json
{
  "targets": ".SELECTOR",
  "sequence": [{
    "translateX": [30, 0],
    "opacity": [0, 1],
    "duration": 600
  }],
  "stagger": {
    "each": 80,
    "from": "first"
  },
  "meta": {
    "description": "DESCRIPTION",
    "tags": ["stagger", "list", "entrance"]
  }
}
```

### Template 4: Timeline (Sequencial)
```json
{
  "targets": ".SELECTOR",
  "mode": "timeline",
  "sequence": [
    {
      "scale": [0.8, 1],
      "opacity": [0, 1],
      "duration": 300,
      "easing": "easeOutQuad"
    },
    {
      "translateY": [20, 0],
      "duration": 200,
      "easing": "easeOutCubic"
    }
  ],
  "meta": {
    "description": "DESCRIPTION",
    "tags": ["timeline", "sequence", "modal"]
  }
}
```

---

## 📊 Checklist de Qualidade

Antes de adicionar um intent, verifique:

### Estrutura
- [ ] Tem `targets` com selector CSS válido
- [ ] Tem `sequence` com array de steps
- [ ] Cada step tem `duration`
- [ ] Tem `meta` com description e tags

### Propriedades
- [ ] Máximo 2-3 propriedades por step
- [ ] Valores realistas (não 9999, não 0.00001)
- [ ] Duration entre 400-1200ms
- [ ] Easing comum (easeOut*, easeInOut*)

### Semântica
- [ ] Selector faz sentido (.card, .button, não .x)
- [ ] Description clara (não "animation")
- [ ] Tags relevantes (entrada, hover, etc)

---

## 🎯 Exemplos por Categoria

### Categoria: Entrance (Score alto 0.85+)

```json
// Fade in
{"targets": ".fade-in", "sequence": [{"opacity": [0, 1], "duration": 600}]}

// Slide up
{"targets": ".slide-up", "sequence": [{"translateY": [50, 0], "opacity": [0, 1], "duration": 800}]}

// Scale in
{"targets": ".scale-in", "sequence": [{"scale": [0, 1], "opacity": [0, 1], "duration": 700}]}

// Rotate in
{"targets": ".rotate-in", "sequence": [{"rotate": [90, 0], "opacity": [0, 1], "duration": 900}]}
```

### Categoria: Hover (Score alto 0.80+)

```json
// Scale hover
{"targets": ".hover-scale", "sequence": [{"scale": [1, 1.1], "duration": 300}]}

// Lift hover
{"targets": ".hover-lift", "sequence": [{"translateY": [0, -5], "duration": 300}]}

// Rotate hover
{"targets": ".hover-rotate", "sequence": [{"rotate": [0, 5], "duration": 200}]}
```

### Categoria: Stagger (Score alto 0.82+)

```json
// List stagger
{"targets": ".list-item", "sequence": [{"translateX": [30, 0], "opacity": [0, 1]}], "stagger": {"each": 80}}

// Grid stagger
{"targets": ".grid-item", "sequence": [{"scale": [0, 1]}], "stagger": {"each": 50, "from": "center"}}
```

---

## 🚀 Plano de Ação: 0 → Score Alto

### Semana 1: Fundação (Score: 0.70 → 0.75)
```bash
# 1. Criar 5 intents básicos
# fade, slide, scale, rotate, combo

# 2. Executar RLHF
.\rlhf_pipeline.ps1
```

### Semana 2: Variações (Score: 0.75 → 0.82)
```bash
# 1. Gerar variações automáticas
python tools/generate_intent_variations.py

# 2. Executar RLHF 2x
.\rlhf_pipeline.ps1
.\rlhf_pipeline.ps1
```

### Semana 3: Avançado (Score: 0.82 → 0.88)
```bash
# 1. Adicionar stagger e timeline
# Criar 5 intents com stagger
# Criar 3 intents com timeline

# 2. Executar RLHF 2x
.\rlhf_pipeline.ps1
.\rlhf_pipeline.ps1
```

### Resultado Final
- Dataset: 10 → 50+ samples
- Score: 0.70 → 0.88+
- Modelo: Production-ready!

---

## 💡 Dicas Finais

### Dica 1: Comece Simples
❌ Não comece com 50 intents complexos  
✅ Comece com 5 intents simples

### Dica 2: Padrões Repetidos
❌ Não crie 20 intents todos diferentes  
✅ Crie 5 padrões com 4 variações cada

### Dica 3: Execute RLHF Múltiplas Vezes
❌ Não execute RLHF 1x e pare  
✅ Execute 5-10x para dataset grande

### Dica 4: Monitore o Score
```bash
# Após cada RLHF, veja o score médio
# Se score > 0.80, está bom!
# Se score < 0.70, simplifique intents
```

### Dica 5: Use o Gerador
```bash
# Gera 15 intents de alta qualidade
python tools/generate_intent_variations.py
```

---

## 📚 Recursos

- **Gerar variações**: `python tools/generate_intent_variations.py`
- **Validar setup**: `python tools/validate_rlhf_v4.py`
- **Executar RLHF**: `.\rlhf_pipeline.ps1`
- **Schema JSON**: `data/schemas/intent.schema.json`

---

## ✅ Resumo Executivo

### Para Score Alto (0.85+):
1. ✅ 2-3 propriedades máximo
2. ✅ Valores realistas (-200 a 200)
3. ✅ Duration 600-1000ms
4. ✅ Meta descritivo
5. ✅ Padrões comuns

### Para Aprendizado Rápido:
1. ✅ Comece com 5 intents básicos
2. ✅ Crie 3-5 variações de cada padrão
3. ✅ Use gerador automático
4. ✅ Execute RLHF múltiplas vezes (5-10x)
5. ✅ Monitore score e dataset size

### Comando Mágico:
```bash
# 1. Gerar intents
python tools/generate_intent_variations.py

# 2. RLHF (repetir 5x)
.\rlhf_pipeline.ps1
```

**Resultado**: Dataset grande + Score alto + Modelo excelente! 🚀
