# DSL (Domain-Specific Language) Reference

## Overview

A DSL do **animejs-gen** é uma linguagem declarativa baseada em JSON para especificar animações AnimeJS.

## Schema

Ver `data/schemas/intent.schema.json` para a definição formal.

## Structure

```json
{
  "targets": "<selector>",
  "mode": "timeline|single",
  "sequence": [ /* animation steps */ ],
  "stagger": { /* stagger config */ },
  "delay": 0,
  "reducedMotion": { /* a11y config */ },
  "meta": { /* metadata */ }
}
```

## Properties

### `targets` (required)

Seletor CSS ou array de seletores.

**Type:** `string | array`

**Examples:**
```json
"targets": ".box"
"targets": [".card", ".button"]
"targets": "#hero"
```

---

### `mode` (optional)

Modo de execução.

**Type:** `"timeline" | "single"`  
**Default:** `"timeline"`

- `timeline`: Usa `anime.timeline()` para sequenciar múltiplos steps
- `single`: Usa `anime()` direto (para 1 step apenas)

---

### `sequence` (required)

Array de steps de animação.

**Type:** `array<AnimationStep>`

**AnimationStep:**
```json
{
  "translateX": [from, to] | value,
  "translateY": [from, to] | value,
  "scale": [from, to] | value,
  "rotate": [from, to] | value,
  "opacity": [from, to] | value,
  "duration": number,
  "delay": number,
  "easing": string,
  "loop": boolean | number,
  "direction": "normal" | "reverse" | "alternate"
}
```

**Properties:**
- **Transform/Style**: `translateX`, `translateY`, `scale`, `rotate`, `opacity`
  - Format: `[from, to]` ou single value
  - Units: px for translate, deg for rotate, 0-1 for opacity/scale
- **duration** (ms): Length of animation
- **delay** (ms): Delay before start
- **easing**: AnimeJS easing function (e.g., `"easeInOutQuad"`)
- **loop**: `true` (infinite), `false`, or number of iterations
- **direction**: Playback direction

**Example:**
```json
"sequence": [
  {
    "translateY": [-50, 0],
    "opacity": [0, 1],
    "duration": 600,
    "easing": "easeOutCubic"
  },
  {
    "scale": [1, 1.1, 1],
    "duration": 300
  }
]
```

---

### `stagger` (optional)

Stagger timing for multiple targets.

**Type:** `object`

**Properties:**
```json
{
  "each": number,        // Delay between each element (ms)
  "from": string         // Starting point
}
```

**`from` values:**
- `"first"`: Start from first element
- `"last"`: Start from last element
- `"center"`: Start from center
- `"random"`: Random order

**Example:**
```json
"stagger": {
  "each": 100,
  "from": "first"
}
```

---

### `delay` (optional)

Global delay antes de iniciar animação.

**Type:** `number` (ms)  
**Default:** `0`

---

### `reducedMotion` (optional)

Configuração de acessibilidade para `prefers-reduced-motion`.

**Type:** `object`

**Properties:**
```json
{
  "mode": "skip" | "shorten" | "scaleDown",
  "factor": number
}
```

**Modes:**
- `skip`: Não anima (instant)
- `shorten`: Reduz duração por `factor`
- `scaleDown`: Reduz amplitude por `factor`

**Default:**
```json
{
  "mode": "shorten",
  "factor": 0.35
}
```

**Example:**
```json
"reducedMotion": {
  "mode": "shorten",
  "factor": 0.5
}
```

---

### `meta` (optional)

Metadata para organização.

**Type:** `object`

**Properties:**
```json
{
  "description": string,
  "tags": array<string>
}
```

**Example:**
```json
"meta": {
  "description": "Card entrance animation",
  "tags": ["fade", "slide", "entrance"]
}
```

---

## Complete Example

```json
{
  "targets": ".card",
  "mode": "timeline",
  "sequence": [
    {
      "translateY": [-100, 0],
      "opacity": [0, 1],
      "duration": 800,
      "easing": "easeOutExpo",
      "delay": 0
    },
    {
      "scale": [1, 1.05, 1],
      "duration": 400,
      "easing": "easeInOutQuad"
    },
    {
      "rotate": [0, 5, 0],
      "duration": 200
    }
  ],
  "stagger": {
    "each": 100,
    "from": "first"
  },
  "delay": 200,
  "reducedMotion": {
    "mode": "shorten",
    "factor": 0.3
  },
  "meta": {
    "description": "Card cascade entrance with bounce",
    "tags": ["entrance", "stagger", "bounce"]
  }
}
```

**Generated Output (React):**
```tsx
import React, { useEffect, useRef } from 'react'
import anime from 'animejs'

export default function CardAnimation() {
  const rootRef = useRef<HTMLDivElement>(null)
  
  useEffect(() => {
    if (!rootRef.current) return
    
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    const factor = reducedMotion ? 0.3 : 1
    
    const timeline = anime.timeline({
      targets: rootRef.current.querySelectorAll('.card'),
      easing: 'easeOutExpo',
      delay: anime.stagger(100 * factor)
    })
    
    timeline
      .add({
        translateY: [-100, 0],
        opacity: [0, 1],
        duration: 800 * factor,
        delay: 200 * factor
      })
      .add({
        scale: [1, 1.05, 1],
        duration: 400 * factor,
        easing: 'easeInOutQuad'
      })
      .add({
        rotate: [0, 5, 0],
        duration: 200 * factor
      })
    
    return () => anime.remove(rootRef.current?.querySelectorAll('.card'))
  }, [])
  
  return (
    <div ref={rootRef}>
      <div className="card">Card 1</div>
      <div className="card">Card 2</div>
      <div className="card">Card 3</div>
    </div>
  )
}
```

---

## Easing Functions

AnimeJS suporta vários easings. Exemplos:

- **Linear:** `linear`
- **Quad:** `easeInQuad`, `easeOutQuad`, `easeInOutQuad`
- **Cubic:** `easeInCubic`, `easeOutCubic`, `easeInOutCubic`
- **Quart:** `easeInQuart`, `easeOutQuart`, `easeInOutQuart`
- **Expo:** `easeInExpo`, `easeOutExpo`, `easeInOutExpo`
- **Elastic:** `easeInElastic`, `easeOutElastic`, `easeInOutElastic`
- **Bounce:** `easeInBounce`, `easeOutBounce`, `easeInOutBounce`

Ver [AnimeJS Easing](https://animejs.com/documentation/#pennerFunctions) para lista completa.

---

## Best Practices

### ✅ DO
- Use `translateX/Y` ao invés de `left/top` (melhor performance)
- Use `opacity` para fades (GPU-acelerado)
- Adicione `reducedMotion` para acessibilidade
- Mantenha `duration` < 1000ms para UX fluida
- Use `stagger` para listas

### ❌ DON'T
- Evite animar `width`, `height`, `left`, `top` (causa reflow)
- Não use durações muito longas (>2s)
- Não esqueça `cleanup` em React (`anime.remove()`)
- Não ignore `prefers-reduced-motion`

---

## Validation

### JSON Schema
```bash
# Python
pip install jsonschema
python -c "
import json, jsonschema
schema = json.load(open('data/schemas/intent.schema.json'))
intent = json.load(open('my_intent.json'))
jsonschema.validate(intent, schema)
print('Valid!')
"
```

### CLI Validation (futuro)
```bash
animejs-gen validate my_intent.json
```

---

## Extensions

### Custom Properties (futuro)
```json
{
  "targets": ".svg-path",
  "sequence": [{
    "d": "M0,0 L100,100",  // SVG path morphing
    "duration": 1000
  }]
}
```

### 3D Transforms (futuro)
```json
{
  "targets": ".box",
  "sequence": [{
    "translateZ": [0, 100],
    "rotateY": [0, 360],
    "duration": 2000
  }]
}
```

### Callbacks (futuro)
```json
{
  "targets": ".element",
  "sequence": [{
    "translateX": [0, 100],
    "duration": 500,
    "onComplete": "handleComplete"
  }]
}
```

---

## FAQ

**Q: Posso animar múltiplos elementos com targets diferentes?**  
A: Sim, use array: `"targets": [".card", ".button"]`

**Q: Como fazer animação infinita?**  
A: Use `"loop": true` em um step

**Q: Como inverter animação?**  
A: Use `"direction": "reverse"` ou `"alternate"`

**Q: Suporta SVG?**  
A: Sim, use seletores SVG. Morphing (futuro)

**Q: Como debugar intent inválido?**  
A: Valide com JSON Schema ou use logs do gerador

---

**Ver também:**
- [API.md](./API.md) - API Reference
- [ARCHITECTURE.md](./ARCHITECTURE.md) - System Design
- [AnimeJS Docs](https://animejs.com/documentation/)
