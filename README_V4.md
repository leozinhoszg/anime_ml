# AnimeJS Generator - v4 API

## 🚀 Migração Concluída

**Data**: 2025-10-19 21:42:09  
**Backup**: `backups\v3_backup_20251019_214209`

## 📝 Mudanças Principais

### API v3 → v4

| Recurso | v3 | v4 |
|---------|----|----|
| **Import** | `import anime from 'animejs'` | `import { animate } from 'animejs'` |
| **Animação** | `anime({ ... })` | `animate('.element', { ... })` |
| **Timeline** | `anime.timeline()` | `createTimeline()` |
| **Stagger** | `delay: anime.stagger(100)` | `stagger(100)` (parâmetro) |
| **Easing** | `easing: 'easeOutQuad'` | `ease: 'out(2)'` |

### Exemplos v4

```javascript
// Animação simples
import { animate } from 'animejs'

animate('.element', {
  translateY: [-50, 0],
  opacity: [0, 1],
  duration: 800,
  ease: 'out(3)'
})

// Com stagger
import { animate, stagger } from 'animejs'

animate('.items', {
  scale: [0, 1],
  duration: 600
}, stagger(100))

// Timeline
import { createTimeline } from 'animejs'

const tl = createTimeline()
tl.add('.element', { opacity: [0, 1] })
  .add('.element', { scale: [1, 1.2] })
```

## 🔙 Reverter para v3

Se necessário, restaure os backups:

```bash
# Restaurar prompt
cp backups\v3_backup_20251019_214209/prompt_runtime_v3.txt generator/prompt_runtime.txt

# Restaurar dataset
cp backups\v3_backup_20251019_214209/samples_v3.jsonl data/samples.jsonl

# Re-treinar
python training/sft_lora.py
```

## 📊 Dataset v4

- **Samples**: 10
- **API**: v4 modular
- **Cobertura**: básico + avançado
- **Formato**: React TypeScript

## 🎯 Próximos Passos

1. **Re-treinar modelo**: `python training/sft_lora.py`
2. **Testar geração**: `python generator/cli.py --intent example_intent.json`
3. **RLHF**: `./rlhf_pipeline.ps1`

## 📚 Documentação v4

- [AnimeJS v4 Docs](https://animejs.com)
- [Migration Guide](https://animejs.com/documentation/v4/migration)
- [Examples](https://animejs.com/documentation/v4/examples)
