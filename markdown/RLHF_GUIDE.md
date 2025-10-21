# Guia Rápido de RLHF - Aprendizado Contínuo

## Como Funciona

O sistema RLHF (Reinforcement Learning from Human Feedback) melhora o modelo continuamente:

1. **Gera Código** - Modelo atual gera código para intents
2. **Avalia** - Sistema calcula score (0-1) baseado em qualidade
3. **Seleciona** - Apenas código bom (score > 0.6) é mantido
4. **Re-treina** - Modelo aprende com os bons exemplos

## Uso Simples

### Opção 1: Pipeline Completo (Automático)

`powershell
.\rlhf_pipeline.ps1
`

Isso executa:
1. Coleta telemetria
2. Treina reward model
3. Executa RLHF
4. Re-treina modelo

**Tempo**: ~30-45 minutos

### Opção 2: Passo a Passo (Manual)

`powershell
# 1. Coletar métricas (5-10 min)
python training/reward/build_telemetry.py

# 2. Treinar reward model (10-15 min)
python training/reward/train_reward.py

# 3. Executar RLHF (5 min)
python training/reward/ppo_rlhf.py

# 4. Re-treinar modelo (15-20 min)
python training/sft_lora.py
`

## Preparação

### Crie Novos Intents

Crie arquivos *_intent.json com diferentes animações:

`json
// hover_intent.json
{
  \"targets\": \".button\",
  \"sequence\": [
    {\"scale\": [1, 1.1], \"duration\": 200}
  ]
}
`

`json
// scroll_intent.json
{
  \"targets\": \".section\",
  \"sequence\": [
    {\"translateY\": [50, 0], \"opacity\": [0, 1], \"duration\": 600}
  ]
}
`

## Ciclo de Melhoria

`
Dataset Inicial (13 samples)
    ↓
[RLHF Iteração 1]
    ↓
Dataset (18 samples) - 5 novos
    ↓
[RLHF Iteração 2]
    ↓
Dataset (23 samples) - 5 novos
    ↓
[Continua...]
`

## Métricas

O sistema avalia:

- **Qualidade do Código** (40%): imports, cleanup, boas práticas
- **Performance** (30%): FPS estimado
- **Consistência** (20%): Variação de frames
- **Sem Erros** (10%): Sintaxe válida

**Score Final**: 0.0 (péssimo) a 1.0 (perfeito)

## Arquivos Gerados

`
out/
├── telemetry.jsonl        # Métricas coletadas
├── reward/
│   └── model/            # Reward model treinado
└── sft/
    └── model/            # Modelo melhorado
`

## Monitoramento

Veja o progresso:

`powershell
# Ver scores de telemetria
cat out/telemetry.jsonl

# Ver quantos samples no dataset
(Get-Content data/samples.jsonl).Count
`

## Troubleshooting

### \"Nenhum exemplo com reward alto\"
- Crie mais intents variados
- Ajuste threshold em ppo_rlhf.py (linha 96)

### \"Modelo não melhorou\"
- Execute mais iterações RLHF
- Adicione mais intents diferentes
- Revise exemplos gerados manualmente

## Próximos Passos

1. Crie 5-10 intents novos
2. Execute pipeline: .\rlhf_pipeline.ps1
3. Teste modelo: python generator/cli.py --intent test.json --out test.tsx
4. Repita!

## Comparação

| Iteração | Samples | Qualidade Estimada |
|----------|---------|---------------------|
| 0 (Inicial) | 13 | Básica |
| 1 | ~18 | +15% melhor |
| 2 | ~23 | +30% melhor |
| 3 | ~28 | +45% melhor |
| 5 | ~38 | +70% melhor |

Cada iteração adiciona 3-7 samples de qualidade!

## Comandos Rápidos

`powershell
# Executar pipeline completo
.\rlhf_pipeline.ps1

# Apenas coletar telemetria
python training/reward/build_telemetry.py

# Ver quantos samples
(Get-Content data/samples.jsonl).Count

# Testar modelo atual
python generator/cli.py --intent example_intent.json --out test.tsx
`

## Dicas

✅ Crie intents variados (hover, scroll, exit, loading, etc)
✅ Execute pipeline regularmente (semanal)
✅ Revise código gerado ocasionalmente
✅ Mantenha apenas bons exemplos

❌ Não adicione muitos samples ruins
❌ Não espere melhorias mágicas sem novos intents
❌ Não pare de iterar!

🚀 **Quanto mais você executar, melhor fica!**
