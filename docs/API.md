# API Documentation

## REST API

### Start Server
```bash
uvicorn generator.api:app --reload --port 8000
```

### Endpoints

#### `POST /generate`

Gera código AnimeJS a partir de um intent JSON.

**Request Body:**
```json
{
  "intent_json": {
    "targets": ".element",
    "sequence": [
      {
        "translateX": [0, 100],
        "duration": 500,
        "easing": "easeInOutQuad"
      }
    ]
  },
  "target": "react_component"
}
```

**Parameters:**
- `intent_json` (object, required): Intent DSL conforme schema
- `target` (string, optional): `"react_component"` ou `"html_script"` (default: `"react_component"`)

**Response:**
```json
{
  "code": "import React, { useEffect, useRef } from 'react'\nimport anime from 'animejs'\n\n..."
}
```

**Status Codes:**
- `200`: Sucesso
- `422`: Intent inválido
- `500`: Erro no modelo

**Example (curl):**
```bash
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{
    "intent_json": {
      "targets": ".box",
      "sequence": [{"scale": [0, 1], "duration": 600}]
    },
    "target": "html_script"
  }'
```

**Example (Python):**
```python
import requests

response = requests.post(
    "http://localhost:8000/generate",
    json={
        "intent_json": {
            "targets": ".card",
            "sequence": [{"opacity": [0, 1], "duration": 500}]
        },
        "target": "react_component"
    }
)

print(response.json()["code"])
```

---

## Python API

### Module: `generator.infer`

#### `generate_code(intent, target)`

Gera código a partir de intent.

**Parameters:**
- `intent` (dict): Intent JSON
- `target` (str): `"react_component"` ou `"html_script"`

**Returns:** (str) Código gerado

**Example:**
```python
from generator.infer import generate_code

intent = {
    "targets": ".element",
    "sequence": [{"translateY": [0, 50], "duration": 400}]
}

code = generate_code(intent, "react_component")
print(code)
```

---

## CLI

### `generator.cli`

```bash
python generator/cli.py \
  --intent <path-to-intent.json> \
  --target <react_component|html_script> \
  --out <output-file>
```

**Arguments:**
- `--intent` (required): Path para arquivo JSON com intent
- `--target` (optional): Tipo de código a gerar (default: `react_component`)
- `--out` (required): Path para salvar código gerado

**Example:**
```bash
python generator/cli.py \
  --intent example_intent.json \
  --target react_component \
  --out MyComponent.tsx
```

---

## Training API

### Module: `training.sft_lora`

#### `main()`

Treina modelo usando samples em `data/samples.jsonl`.

**Environment Variables:**
- `BASE_MODEL` (optional): Modelo base HuggingFace (default: `bigcode/starcoder2-7b`)

**Example:**
```bash
export BASE_MODEL=codellama/CodeLlama-7b-hf
python training/sft_lora.py
```

---

## Evaluation API

### Module: `eval.runner`

#### `runOne({ code, id })`

Executa código em browser headless e coleta métricas.

**Parameters:**
- `code` (string): Código JavaScript para avaliar
- `id` (string): Identificador único

**Returns:** Promise<Metrics>

**Example (Node.js):**
```javascript
import { runOne } from './eval/runner.mjs'

const code = `anime({ targets: '.box', translateX: [0, 100], duration: 500 })`
const metrics = await runOne({ code, id: 'test-1' })
console.log(metrics)
// { fps: 59.8, frame_std_ms: 2.1, frames: 149, duration_ms: 2500 }
```

### Module: `eval.metrics`

#### `computeMetrics(perf)`

Calcula FPS e variance de frames.

**Parameters:**
- `perf` (object): `{ stamps: number[], start: number, end: number }`

**Returns:** `{ fps, frame_std_ms, frames, duration_ms }`

---

## Schema Validation

### Intent Schema

Ver `data/schemas/intent.schema.json` para schema completo.

**Validação (Python):**
```python
import json
import jsonschema

schema = json.load(open('data/schemas/intent.schema.json'))
intent = json.load(open('example_intent.json'))

jsonschema.validate(intent, schema)  # Throws se inválido
```

**Validação (Node.js):**
```javascript
import Ajv from 'ajv'
import schema from './data/schemas/intent.schema.json' assert { type: 'json' }

const ajv = new Ajv()
const validate = ajv.compile(schema)
const valid = validate(intent)
if (!valid) console.error(validate.errors)
```

---

## Error Handling

### Common Errors

**ModelNotFoundError:**
```
FileNotFoundError: [Errno 2] No such file or directory: 'out/sft/model'
```
**Solução:** Treine o modelo com `python training/sft_lora.py`

**SchemaValidationError:**
```
ValidationError: 'targets' is a required property
```
**Solução:** Verifique que o intent tem todas as propriedades obrigatórias

**GPU OutOfMemory:**
```
RuntimeError: CUDA out of memory
```
**Solução:** Reduza batch_size ou use CPU (`device_map='cpu'`)

---

## Rate Limiting (Futuro)

Em produção, considere rate limiting:

```python
from fastapi import FastAPI
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app = FastAPI()
app.state.limiter = limiter

@app.post("/generate")
@limiter.limit("10/minute")
async def generate(req: GenReq):
    ...
```
