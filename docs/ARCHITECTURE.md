# Architecture

## Overview

O **animejs-gen** é um sistema de geração de código baseado em ML que transforma intenções declarativas (DSL JSON) em código AnimeJS funcional.

```
┌─────────────┐
│ Intent JSON │
│   (DSL)     │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│ Prompt Builder  │
│   + Template    │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│  LLM (SFT+LoRA) │  ◄── Training: data/samples.jsonl
│  StarCoder2-7B  │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Generated Code  │
│  React or HTML  │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐       ┌──────────────┐
│ Playwright Eval │ ────► │ Metrics      │
│ (Browser Test)  │       │ (FPS, std)   │
└─────────────────┘       └──────┬───────┘
                                 │
                                 ▼
                          ┌──────────────┐
                          │ Reward Model │ (Opcional)
                          │   + RLHF     │
                          └──────────────┘
```

## Components

### 1. Data Layer (`data/`)

**Schema:** `intent.schema.json`
- Define estrutura da DSL
- Valida intents
- Documentação implícita

**Samples:** `samples.jsonl`
- Pares (intent, código)
- Formato: 1 JSON por linha
- Usado para SFT

### 2. Training Pipeline (`training/`)

#### SFT (Supervised Fine-Tuning)
- **File:** `sft_lora.py`
- **Model:** StarCoder2-7B (default)
- **Technique:** LoRA (r=16, alpha=32)
- **Data:** `samples.jsonl` → tokenize → train
- **Output:** `out/sft/model/`

**Flow:**
```python
samples.jsonl
  → build_rows()
  → format_input() + labels
  → tokenize
  → DataCollatorForLanguageModeling
  → Trainer.train()
  → save_pretrained()
```

#### Reward Model (Opcional)
- **Files:** `reward/train_reward.py`
- **Input:** Telemetria (FPS, std) + labels humanos
- **Output:** Score [0, 1]
- **Architecture:** CodeBERT encoder + linear head

#### RLHF (Opcional)
- **File:** `reward/ppo_rlhf.py`
- **Library:** TRL (Transformers Reinforcement Learning)
- **Flow:** Generate → Reward → PPO update → Repeat

### 3. Generator (`generator/`)

#### Inference Engine
- **File:** `infer.py`
- **Function:** `generate_code(intent, target)`
- **Prompt:** System + Intent + Target marker
- **Generation:** Greedy/sampling with constraints

#### CLI
- **File:** `cli.py`
- **Usage:** `python generator/cli.py --intent X --target Y --out Z`

#### API
- **File:** `api.py`
- **Framework:** FastAPI
- **Endpoint:** `POST /generate`
- **Format:** JSON in/out

### 4. Evaluation (`eval/`)

#### Runner
- **File:** `runner.mjs`
- **Tool:** Playwright (headless Chrome)
- **Process:**
  1. Inject code into HTML shell
  2. Run animation for 2.5s
  3. Collect frame timestamps
  4. Compute metrics
  5. Save to JSON

#### Metrics
- **File:** `metrics.ts`
- **Computed:**
  - FPS (frames per second)
  - Frame variance (smoothness)
  - Duration, total frames

#### Linter
- **File:** `babellint.mjs`
- **Tool:** Babel parser + AST traverse
- **Checks:**
  - No `left`/`top` animations (use transforms)
  - Cleanup present (`anime.remove()`)

### 5. Lint Rules (`lint/`)

**ESLint + Prettier**
- TypeScript/React support
- Enforces style consistency

**Custom Rules** (`rules.md`)
- AnimeJS best practices
- Performance guidelines

## Data Flow

### Training Phase
```
data/samples.jsonl
  ↓
format_input() → [INSTRUÇÕES] + [INTENT_JSON] + [TARGET]
  ↓
tokenize → input_ids + labels
  ↓
LoRA fine-tune (StarCoder2-7B)
  ↓
out/sft/model/
```

### Inference Phase
```
User Intent (JSON)
  ↓
build_prompt() → formatted prompt
  ↓
model.generate() → raw text
  ↓
post-process → extract code
  ↓
Return to user
```

### Evaluation Phase
```
Generated Code
  ↓
Inject into HTML shell
  ↓
Playwright: launch browser, goto file://
  ↓
Capture frame timestamps (RAF loop)
  ↓
computeMetrics(timestamps)
  ↓
Save metrics.json
```

## Tech Stack

### Python
- **Transformers**: Model loading, training
- **PEFT**: LoRA implementation
- **Datasets**: Data loading
- **FastAPI**: REST API
- **Torch**: Deep learning backend

### JavaScript/TypeScript
- **Playwright**: Browser automation
- **Babel**: AST parsing for linting
- **AnimeJS**: Target library (eval only)

### Models
- **Base**: StarCoder2-7B (7B params, code-focused)
- **Alternative**: CodeLlama, DeepSeek-Coder
- **Technique**: LoRA (reduces GPU memory)

## Design Decisions

### Why LoRA?
- Reduces trainable params (16M vs 7B)
- Lower GPU memory requirement
- Faster training
- Easy to swap/merge

### Why StarCoder2?
- State-of-art code generation
- Supports long context (4096+ tokens)
- Open license (BigCode OpenRAIL-M)
- Active community

### Why Playwright?
- Cross-browser support
- Headless testing
- Accurate performance metrics
- JavaScript execution environment

### Why DSL instead of NL?
- Structured → easier to learn
- Unambiguous semantics
- Validates before generation
- Composable and extensible

### Intent Schema Design
- JSON Schema for validation
- Mirrors AnimeJS API closely
- Extensions: `reducedMotion`, `meta`
- Future-proof with `additionalProperties: false`

## Scaling Considerations

### Data
- Current: ~3 samples (demo)
- Target: 10K+ samples
- Sources: Scrape CodePen, GitHub, manual curation

### Model
- Current: 7B params
- Alternatives: 3B (faster), 13B (better quality)
- Quantization: 4-bit/8-bit for inference

### Inference
- Batching: Process multiple requests together
- Caching: Cache common intents
- GPU: Single A100 can serve ~10 req/s

### Evaluation
- Parallel: Run multiple Playwright instances
- Distributed: Use cloud CI (GitHub Actions)

## Security

### Input Validation
- JSON Schema validation
- Sanitize intent before prompt
- Limit intent size

### Code Execution
- Eval runs in isolated browser
- No access to filesystem
- Timeouts prevent infinite loops

### API
- Rate limiting (future)
- Authentication (future)
- Input sanitization

## Monitoring

### Training
- Loss curves (TensorBoard)
- Checkpoint saving
- Validation set metrics

### Inference
- Latency tracking
- Error rates
- Model version

### Evaluation
- Aggregate metrics over time
- Detect regressions
- Compare baselines

## Future Enhancements

### Multi-Task
- Support Vue, Svelte, Angular
- Unify DSL across frameworks
- Framework-agnostic generation

### Advanced Animations
- SVG morphing
- Canvas 2D/WebGL
- 3D (Three.js)

### Interactive
- Visual editor (drag-drop)
- Real-time preview
- Timeline scrubbing

### Intelligence
- Auto-suggest intents from video
- Optimize for performance
- A/B test generated variants

---

**Last Updated:** 2025-01-XX  
**Version:** 0.1.0
