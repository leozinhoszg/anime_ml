# PowerShell script para treinar o modelo animejs-gen
# Uso: .\train.ps1 [options]

param(
    [string]$BaseModel = "bigcode/starcoder2-7b",
    [int]$Epochs = 5,
    [switch]$Help
)

if ($Help) {
    Write-Host "=== Animejs-Gen Training Script ===" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Uso:" -ForegroundColor Yellow
    Write-Host "  .\train.ps1                    # Treino padrão"
    Write-Host "  .\train.ps1 -Epochs 10         # 10 épocas"
    Write-Host "  .\train.ps1 -BaseModel 'codellama/CodeLlama-7b-hf'"
    Write-Host ""
    Write-Host "Opções:" -ForegroundColor Yellow
    Write-Host "  -BaseModel    Modelo base do HuggingFace (default: starcoder2-7b)"
    Write-Host "  -Epochs       Número de épocas (default: 5)"
    Write-Host "  -Help         Mostra esta mensagem"
    Write-Host ""
    Write-Host "Exemplos:" -ForegroundColor Yellow
    Write-Host "  .\train.ps1"
    Write-Host "  .\train.ps1 -Epochs 10 -BaseModel 'Salesforce/codegen-2B-mono'"
    Write-Host ""
    exit 0
}

Write-Host "=== AnimejsGen Training ===" -ForegroundColor Cyan
Write-Host ""

# Verifica ambiente virtual
if (-not (Test-Path ".venv")) {
    Write-Host "❌ Ambiente virtual não encontrado!" -ForegroundColor Red
    Write-Host "Execute: python -m venv .venv" -ForegroundColor Yellow
    exit 1
}

# Ativa ambiente
Write-Host "Ativando ambiente virtual..." -ForegroundColor Green
& .\.venv\Scripts\Activate.ps1

# Verifica dependências
Write-Host "Verificando dependências..." -ForegroundColor Green
$deps = @("transformers", "torch", "peft", "datasets")
foreach ($dep in $deps) {
    $installed = python -c "import $dep; print('ok')" 2>$null
    if ($installed -ne "ok") {
        Write-Host "❌ Dependência $dep não instalada!" -ForegroundColor Red
        Write-Host "Execute: pip install -r requirements.txt" -ForegroundColor Yellow
        exit 1
    }
}

# Verifica samples
Write-Host "Verificando samples..." -ForegroundColor Green
if (-not (Test-Path "data\samples.jsonl")) {
    Write-Host "❌ Arquivo data\samples.jsonl não encontrado!" -ForegroundColor Red
    exit 1
}

$sampleCount = (Get-Content "data\samples.jsonl" | Measure-Object -Line).Lines
Write-Host "✅ $sampleCount samples encontrados" -ForegroundColor Green
Write-Host ""

# Info do treino
Write-Host "=== Configuração do Treino ===" -ForegroundColor Cyan
Write-Host "Modelo base:    $BaseModel" -ForegroundColor White
Write-Host "Épocas:         $Epochs" -ForegroundColor White
Write-Host "Samples:        $sampleCount" -ForegroundColor White
Write-Host "Output dir:     out\sft\model" -ForegroundColor White
Write-Host ""

# Confirma
$confirm = Read-Host "Iniciar treino? (s/N)"
if ($confirm -ne "s" -and $confirm -ne "S") {
    Write-Host "Treino cancelado." -ForegroundColor Yellow
    exit 0
}

# Define variáveis de ambiente
$env:BASE_MODEL = $BaseModel
$env:NUM_EPOCHS = $Epochs

Write-Host ""
Write-Host "=== Iniciando Treino ===" -ForegroundColor Green
Write-Host "Isso pode levar de 5 minutos (GPU) até algumas horas (CPU)..." -ForegroundColor Yellow
Write-Host ""

# Garante que estamos no diretório correto
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

# Executa treino
try {
    python training\sft_lora.py
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "=== ✅ Treino Concluído com Sucesso! ===" -ForegroundColor Green
        Write-Host ""
        Write-Host "Modelo salvo em: out\sft\model\" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "Próximos passos:" -ForegroundColor Yellow
        Write-Host "1. Testar geração:"
        Write-Host "   python generator\cli.py --intent example_intent.json --out test.tsx"
        Write-Host ""
        Write-Host "2. Iniciar API:"
        Write-Host "   uvicorn generator.api:app --reload"
        Write-Host ""
        Write-Host "3. Avaliar performance:"
        Write-Host "   node eval\runner.mjs"
        Write-Host ""
    } else {
        Write-Host ""
        Write-Host "❌ Erro durante o treino!" -ForegroundColor Red
        Write-Host "Verifique os logs acima para detalhes." -ForegroundColor Yellow
        exit 1
    }
} catch {
    Write-Host ""
    Write-Host "❌ Erro ao executar treino: $_" -ForegroundColor Red
    exit 1
}
