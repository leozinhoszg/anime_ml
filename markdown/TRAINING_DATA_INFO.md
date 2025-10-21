# 📊 Training Data Information

## Dataset Atualizado

O dataset de treinamento foi expandido com **13 samples** baseados nos exemplos do anime-master.

---

## 📈 Estatísticas

### Antes
- **Total de samples**: 3
- **React components**: 2
- **HTML scripts**: 1

### Depois
- **Total de samples**: 13
- **React components**: 8
- **HTML scripts**: 5

**Crescimento**: +333% 🚀

---

## 🎯 Tipos de Animações Cobertas

### 1. **Fade In/Out**
- Card fade in com translateY
- Slide in com opacity

### 2. **Transformações**
- Scale + rotate combinados
- Rotação com fade
- Pulse (scale loop)

### 3. **Stagger Effects**
- List stagger horizontal
- Grid stagger com center origin
- Text character reveal

### 4. **Timeline/Sequential**
- Modal animation (multi-step)
- Grid stagger sequence
- Circle animation loop

### 5. **Loop Animations**
- Pulse effect (continuous)
- Bounce effect (continuous)
- Circle rotation loop

### 6. **Complex Transforms**
- Multi-axis movement (translateX + translateY + rotate)
- Elastic easing effects
- Bounce easing effects

---

## 📝 Estrutura dos Samples

Cada sample no `data/samples.jsonl` contém:

```json
{
  "intent_json": {
    "targets": "string",
    "sequence": [...],
    "stagger": {...},
    "mode": "timeline|single",
    "loop": boolean
  },
  "target": "react_component|html_script",
  "code": "string"
}
```

### Exemplo Completo

```json
{
  "intent_json": {
    "targets": ".dot",
    "mode": "timeline",
    "sequence": [
      {"scale": [1, 2], "duration": 300},
      {"scale": [2, 1], "duration": 400}
    ],
    "stagger": {"each": 50, "from": "center"}
  },
  "target": "react_component",
  "code": "import React..."
}
```

---

## 🎨 Padrões Identificados nos Samples

### React Components
**Padrão consistente:**
```typescript
import React, { useEffect, useRef } from 'react'
import anime from 'animejs'

export default function ComponentName() {
  const rootRef = useRef<HTMLDivElement>(null)
  
  useEffect(() => {
    if (!rootRef.current) return
    
    // Animation code
    anime({ ... })
    
    // Cleanup
    return () => anime.remove(rootRef.current?.querySelectorAll('.target'))
  }, [])
  
  return <div ref={rootRef}>...</div>
}
```

### HTML Scripts
**Padrão simples:**
```javascript
anime({ targets: '.element', ...properties })
```

**Com timeline:**
```javascript
const tl = anime.timeline({ ...config })
tl.add({ targets: '.el1', ...props })
  .add({ targets: '.el2', ...props })
```

---

## 🔧 Características Técnicas

### Easings Utilizados
- `easeOutExpo` - Explosão suave (saída)
- `easeInOutQuad` - Entrada/saída quadrática
- `easeOutCubic` - Saída cúbica
- `easeOutBounce` - Bounce no final
- `easeOutElastic(1, .8)` - Elastic com parâmetros
- `linear` - Linear

### Transforms Utilizados
- `translateX` / `translateY` - Movimento
- `scale` - Escala
- `rotate` - Rotação
- `opacity` - Transparência

### Delays e Stagger
- `anime.stagger(value)` - Delay incremental
- `anime.stagger(value, {from: 'center'})` - Do centro
- `anime.stagger(value, {from: 'first'})` - Do início

### Durations
- Rápidas: 200-400ms (micro-interactions)
- Médias: 500-800ms (standard)
- Lentas: 900-1200ms (emphasis)

---

## 📚 Mapeamento Intent → Código

### Simple Animation
```json
{"targets": ".box", "sequence": [{"scale": [0, 1], "duration": 500}]}
```
↓
```js
anime({ targets: '.box', scale: [0, 1], duration: 500 })
```

### Stagger
```json
{"targets": ".item", "sequence": [...], "stagger": {"each": 100}}
```
↓
```js
anime({ targets: '.item', ..., delay: anime.stagger(100) })
```

### Timeline
```json
{"mode": "timeline", "sequence": [{...}, {...}]}
```
↓
```js
const tl = anime.timeline()
tl.add({...}).add({...})
```

### Loop
```json
{"sequence": [{..., "loop": true}]}
```
↓
```js
anime({ ..., loop: true })
```

---

## 🎯 Cobertura de Casos de Uso

| Caso de Uso | Samples | Cobertura |
|-------------|---------|-----------|
| Entrance animations | 5 | ✅ Alta |
| Hover/interaction | 0 | ❌ Baixa |
| Exit animations | 0 | ❌ Baixa |
| Loading states | 2 | ⚠️ Média |
| Scroll animations | 0 | ❌ Baixa |
| Complex sequences | 3 | ⚠️ Média |
| SVG animations | 0 | ❌ Baixa |
| Text effects | 1 | ⚠️ Média |

---

## 🚀 Próximos Passos para Melhorar o Dataset

### Prioridade Alta
1. **Adicionar exit animations** (fade out, slide out)
2. **Hover effects** (scale on hover, color change)
3. **Scroll-triggered animations**
4. **Button interactions** (click effects)

### Prioridade Média
5. **SVG path animations** (line drawing)
6. **Morphing animations** (shape → shape)
7. **Complex text effects** (split, shuffle)
8. **Loading spinners** (diversos tipos)

### Prioridade Baixa
9. **Particle effects**
10. **3D transforms** (rotateX, rotateY, perspective)
11. **Canvas animations**
12. **Physics-based animations**

---

## 📖 Como Adicionar Novos Samples

### 1. Identificar Pattern
Veja exemplos em `anime-master/examples/`

### 2. Criar Intent JSON
```json
{
  "targets": ".element",
  "sequence": [
    {
      "property": [from, to],
      "duration": ms,
      "easing": "easingName"
    }
  ]
}
```

### 3. Escrever Código
**React:**
```typescript
import React, { useEffect, useRef } from 'react'
import anime from 'animejs'

export default function Name() {
  const rootRef = useRef<HTMLDivElement>(null)
  useEffect(() => {
    if (!rootRef.current) return
    anime({ ... })
    return () => anime.remove(...)
  }, [])
  return <div ref={rootRef}>...</div>
}
```

**HTML:**
```javascript
anime({ targets: '.el', ... })
```

### 4. Adicionar ao samples.jsonl
```bash
echo '{"intent_json": {...}, "target": "...", "code": "..."}' >> data/samples.jsonl
```

### 5. Validar
```bash
pytest tests/test_sample.py -v
```

---

## 🔍 Validação do Dataset

### Testes Automáticos
```bash
# Valida formato JSONL
python -c "
import json
with open('data/samples.jsonl', 'r') as f:
    samples = [json.loads(line) for line in f]
    print(f'✅ {len(samples)} samples válidos')
"
```

### Checklist Manual
- [ ] Intent JSON válido (segue schema)
- [ ] Código funcional (sem erros de sintaxe)
- [ ] React: usa useRef e cleanup
- [ ] HTML: código standalone
- [ ] Easing é válido do AnimeJS
- [ ] Durations razoáveis (< 5000ms)
- [ ] Targets CSS válidos

---

## 📊 Análise de Qualidade

### Diversidade
- ✅ Múltiplos tipos de animação
- ✅ React e HTML samples
- ✅ Single e timeline modes
- ⚠️ Poucos easings diferentes
- ❌ Falta SVG, scroll, hover

### Complexidade
- ✅ Simple (3 samples)
- ✅ Medium (7 samples)
- ⚠️ Complex (3 samples)

### Padrões
- ✅ Código consistente
- ✅ Nomenclatura clara
- ✅ Best practices seguidas

---

## 🎓 Treino Recomendado

### Configuração Sugerida

```python
# training/sft_lora.py
TrainingArguments(
    per_device_train_batch_size=1,
    gradient_accumulation_steps=8,
    learning_rate=2e-4,
    num_train_epochs=5,  # Aumentar para 5-10
    warmup_steps=50,
    logging_steps=10,
    save_steps=100,
)

LoraConfig(
    r=16,
    lora_alpha=32,
    lora_dropout=0.05,
    target_modules=["q_proj","v_proj","k_proj","o_proj"]
)
```

### Tempo Estimado
- **GPU (RTX 3080)**: ~5-10 minutos
- **GPU (T4)**: ~15-20 minutos
- **CPU**: ~2-3 horas

### Métricas Esperadas
- **Loss inicial**: ~3.5-4.0
- **Loss final**: ~0.5-1.5
- **Perplexity**: <5.0

---

## 📝 Notas

- Dataset criado a partir de análise dos exemplos do anime-master
- Adaptado para API AnimeJS v3
- Foco em padrões comuns e reutilizáveis
- Prioriza qualidade sobre quantidade

**Última atualização**: 2025-01-19  
**Total de samples**: 13  
**Status**: ✅ Pronto para treino
