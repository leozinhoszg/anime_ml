# Organiza intents em subpasta
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Organizando Intents" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# 1. Criar pasta intents
Write-Host "1. Criando pasta intents/..." -ForegroundColor Yellow
New-Item -ItemType Directory -Path "intents" -Force | Out-Null
Write-Host "   OK: intents/ criado" -ForegroundColor Green

# 2. Mover arquivos
Write-Host ""
Write-Host "2. Movendo arquivos *_intent.json..." -ForegroundColor Yellow
$files = Get-ChildItem -Filter "*_intent.json"
$count = 0
foreach ($file in $files) {
    Move-Item $file.FullName "intents\" -Force
    Write-Host "   OK: $($file.Name) -> intents/$($file.Name)" -ForegroundColor Green
    $count++
}
Write-Host ""
Write-Host "   Total movido: $count arquivos" -ForegroundColor Cyan

# 3. Remover config_v4.json
Write-Host ""
Write-Host "3. Limpando arquivos desnecessarios..." -ForegroundColor Yellow
if (Test-Path "config_v4.json") {
    Remove-Item "config_v4.json" -Force
    Write-Host "   OK: config_v4.json removido" -ForegroundColor Green
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "OK: Organizacao Concluida!" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Intents em: intents/" -ForegroundColor Cyan
Write-Host "Total: $count arquivos" -ForegroundColor Cyan
