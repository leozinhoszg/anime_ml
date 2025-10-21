# 🚀 Sistema RLHF v4 - Guia Completo

## ✅ Status: CONFIGURADO E PRONTO

Sistema RLHF completo para melhorar continuamente o modelo usando API v4 do AnimeJS.

---

## 📋 O Que Foi Configurado

### 1. **Organização de Intents** ✅
- Intents movidos para pasta `intents/`
- Sistema RLHF atualizado para buscar nesta pasta
- Fallback para raiz (compatibilidade retroativa)

### 2. **API v4** ✅
- Prompt do sistema usa API v4
- Dataset de treinamento com código v4
- RLHF gera código v4

### 3. **Arquivos Atualizados** ✅
- `training/reward/build_telemetry.py` - Busca em `intents/`
- `training/reward/ppo_rlhf.py` - Busca em `intents/`
- `generator/prompt_runtime.txt` - API v4

---

## ⚡ Setup em 1 Comando

```powershell
.\setup_rlhf_v4.ps1
```

**Isso faz:**
1. ✅ Move intents para `intents/`
2. ✅ Remove arquivos desnecessários
3. ✅ Valida configuração
4. ✅ Mostra próximos passos

**Tempo**: < 1 minuto

---

## 🎯 Uso do Sistema RLHF v4

### Passo 1: Re-treinar Modelo (Obrigatório)

```bash
python training/sft_lora.py
```

**Por quê?** Modelo precisa aprender API v4.

**Tempo**: 15-20 minutos

**Output esperado:**
```
Carregando samples...
Total de samples: 10

Iniciando treino...
Epoch 1/3 ... loss: 2.5XX ✅
Epoch 2/3 ... loss: 1.9XX ✅
Epoch 3/3 ... loss: 1.5XX ✅

TREINO CONCLUIDO!
```

---

### Passo 2: Executar Pipeline RLHF

```powershell
.\rlhf_pipeline.ps1
```

**O que acontece:**

#### 2.1 Coleta Telemetria
```
Encontrados 15 arquivos de intent  # De intents/
Gerando código e coletando métricas...

Processando: intents/bounce_intent.json
  Score: 0.7XX ✅
Processando: intents/fade_intent.json
  Score: 0.8XX ✅
...
```

#### 2.2 Treina Reward Model
```
Treinando Reward Model...
Epoch 1/10 ... ✅
...
Modelo salvo!
```

#### 2.3 RLHF Adiciona Bons Exemplos
```
Sample 1/15
  Reward: 0.7XX ✅
  
Bons exemplos: 10/15
Adicionando 10 exemplos ao dataset... ✅
```

#### 2.4 Re-treina Modelo
```
Dataset agora tem: 20 samples (10 + 10 novos)
Re-treinando modelo...
TREINO CONCLUIDO!
```

**Tempo total**: 20-30 minutos

**Resultado**: Dataset cresce de 10 → 20 samples (+100%)

---

## 📊 Como o RLHF v4 Funciona

```
┌─────────────────────────────────────────────────┐
│ 1. LEI intents/ (15 arquivos)                   │
└──────────────────┬──────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────┐
│ 2. GERA código v4 para cada intent              │
│    import { animate } from 'animejs'            │
│    animate('.el', {...})                        │
└──────────────────┬──────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────┐
│ 3. AVALIA qualidade (score 0-1)                 │
│    - Sintaxe v4 correta?                        │
│    - Usa animate/createTimeline?                │
│    - Código limpo?                              │
└──────────────────┬──────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────┐
│ 4. ADICIONA bons exemplos (score > 0.6)         │
│    ao data/samples.jsonl                        │
└──────────────────┬──────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────┐
│ 5. RE-TREINA modelo com dataset expandido       │
│    Modelo fica melhor!                          │
└─────────────────────────────────────────────────┘
```

---

## 📁 Estrutura de Arquivos

```
animejs-gen/
├── intents/                    # ← Seus intents aqui
│   ├── bounce_intent.json
│   ├── fade_intent.json
│   ├── flip_intent.json
│   └── ... (15 arquivos)
│
├── data/
│   └── samples.jsonl           # ← Dataset cresce aqui
│
├── generator/
│   └── prompt_runtime.txt      # ← Prompt v4
│
├── training/
│   ├── sft_lora.py            # ← Re-treinar
│   └── reward/
│       ├── build_telemetry.py  # ← Passo 1 RLHF
│       ├── train_reward.py     # ← Passo 2 RLHF
│       └── ppo_rlhf.py         # ← Passo 3 RLHF
│
└── rlhf_pipeline.ps1           # ← Pipeline completo
```

---

## 🔄 Ciclo de Melhoria Contínua

```
Iteração 1:
10 samples → Treina → Gera código → 10/15 bons → Dataset: 20 samples

Iteração 2:
20 samples → Treina → Gera código → 12/15 bons → Dataset: 32 samples

Iteração 3:
32 samples → Treina → Gera código → 14/15 bons → Dataset: 46 samples

...

Iteração N:
Dataset grande → Modelo excelente → Score 0.85+ → Produção!
```

**Execute 5-10 vezes** para modelo production-ready.

---

## 🎨 Criar Novos Intents

Para adicionar mais variedade ao treinamento:

```bash
# 1. Criar novo intent em intents/
cat > intents/parallax_intent.json << 'EOF'
{
  "targets": ".parallax-layer",
  "sequence": [{
    "translateY": [100, -100],
    "duration": 2000
  }],
  "stagger": {"each": 200},
  "meta": {
    "description": "Parallax scroll effect",
    "tags": ["parallax", "scroll", "layer"]
  }
}
EOF

# 2. Executar pipeline
.\rlhf_pipeline.ps1
```

---

## 📈 Métricas de Progresso

### Após Cada Iteração RLHF:

| Métrica | Como Ver | Melhoria Esperada |
|---------|----------|-------------------|
| **Dataset Size** | `wc -l data/samples.jsonl` | +5-10 por iteração |
| **Score Médio** | Output do telemetry | +0.05-0.10 por iteração |
| **Reward RLHF** | Output do ppo_rlhf | Deve passar 0.65+ |
| **Código v4** | Ler samples.jsonl | 100% com `import { animate }` |

---

## ✅ Checklist de Validação

Use antes de cada execução:

```bash
python tools/validate_rlhf_v4.py
```

**Verifica:**
- [x] Pasta `intents/` existe e tem arquivos
- [x] Prompt usa API v4
- [x] Dataset tem código v4
- [x] Arquivos RLHF atualizados
- [x] Modelo está treinado

---

## 🐛 Troubleshooting

### Problema: "Nenhum intent encontrado"

**Solução:**
```bash
# Verificar se intents/ existe
ls intents/

# Se vazio, executar setup
.\setup_rlhf_v4.ps1
```

---

### Problema: Código gerado ainda é v3

**Sintoma:**
```javascript
import anime from 'animejs'  // ❌ v3
anime({ targets: '.el', ... })
```

**Solução:**
```bash
# 1. Verificar prompt
cat generator/prompt_runtime.txt | grep "animate("

# 2. Se não tem, re-migrar
python tools/migrate_to_v4.py

# 3. Re-treinar OBRIGATÓRIO
python training/sft_lora.py
```

---

### Problema: Pipeline muito lento

**Otimizações:**
```bash
# 1. Reduzir número de intents
mv intents/some_*.json intents/backup/

# 2. Usar GPU
nvidia-smi  # Verificar se GPU está sendo usada

# 3. Reduzir épocas
# Editar training/sft_lora.py linha ~XX
num_train_epochs=2  # Era 3
```

---

## 📚 Recursos

- **Validação**: `python tools/validate_rlhf_v4.py`
- **Setup**: `.\setup_rlhf_v4.ps1`
- **Pipeline**: `.\rlhf_pipeline.ps1`
- **Treino**: `python training/sft_lora.py`

---

## 🎯 Próximos Passos

### 1. Setup Inicial (uma vez)
```powershell
.\setup_rlhf_v4.ps1
python training/sft_lora.py
```

### 2. Loop de Melhoria (repetir 5-10x)
```powershell
.\rlhf_pipeline.ps1
```

### 3. Monitorar Progresso
```bash
# Ver tamanho do dataset
wc -l data/samples.jsonl

# Ver último código gerado
tail -n 1 data/samples.jsonl | jq -r '.code'
```

### 4. Produção
Quando dataset tiver 50+ samples e score > 0.80:
```bash
# Treino final
python training/sft_lora.py

# Modelo em: out/sft/model/
# Pronto para deploy!
```

---

## 🎉 Resumo

✅ **Intents organizados** em `intents/`  
✅ **API v4** configurada  
✅ **RLHF automático** funcionando  
✅ **Dataset cresce** a cada iteração  
✅ **Modelo melhora** continuamente  

**Execute:**
```powershell
.\setup_rlhf_v4.ps1
python training/sft_lora.py
.\rlhf_pipeline.ps1
```

**Resultado**: Modelo production-ready em 5-10 iterações! 🚀

---

**Data**: 2025-10-19  
**Versão**: v4.0  
**Status**: ✅ PRONTO PARA USO
