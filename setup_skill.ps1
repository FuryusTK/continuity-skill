param(
    [switch]$Force
)

Write-Host "=== ADK Durable Continuity Skill Setup (Windows) ===" -ForegroundColor Cyan

# Create directories
$durableDir = ".durable"
$checkpointsDir = ".durable\checkpoints"
$toolsDir = "tools"

New-Item -ItemType Directory -Path $durableDir -Force | Out-Null
New-Item -ItemType Directory -Path $checkpointsDir -Force | Out-Null
New-Item -ItemType Directory -Path $toolsDir -Force | Out-Null

Write-Host "[OK] Diretorios criados" -ForegroundColor Green

# Create missing files if needed
$files = @{
    ".durable\memory.md"        = "# Project Memory`n`nPermanent knowledge and context.`n"
    ".durable\lessons.md"       = "# Lessons Learned`n`nMeta-cognitive learnings from this project.`n"
    ".durable\decisions.log"    = "# Critical Decisions Log`n`n"
    ".durable\artifacts.log"    = "# Artifacts Log`n`nList of all important files and their purpose.`n"
    ".durable\current-phase.txt" = "initialization"
}

foreach ($path in $files.Keys) {
    if ((Test-Path $path) -and (-not $Force)) {
        Write-Host "[SKIP] $path ja existe" -ForegroundColor Yellow
    } else {
        Set-Content -Path $path -Value $files[$path] -NoNewline
        Write-Host "[OK] $path criado" -ForegroundColor Green
    }
}

# Create config if missing
$configPath = ".durable\config.json"
if ((Test-Path $configPath) -and (-not $Force)) {
    Write-Host "[SKIP] $configPath ja existe" -ForegroundColor Yellow
} else {
    $config = @{
        autosave = "remind"
        current_mission = "Not yet defined"
        last_checkpoint = $null
    } | ConvertTo-Json
    Set-Content -Path $configPath -Value $config
    Write-Host "[OK] $configPath criado" -ForegroundColor Green
}

Write-Host ""
Write-Host "Sistema pronto para uso!" -ForegroundColor Green
Write-Host ""
Write-Host "Comandos disponiveis:" -ForegroundColor Cyan
Write-Host "  python tools/durable_checkpoint.py init         - Inicializar estrutura" -ForegroundColor White
Write-Host "  python tools/durable_checkpoint.py checkpoint   - Criar checkpoint" -ForegroundColor White
Write-Host "  python tools/durable_checkpoint.py resume       - Mostrar briefing" -ForegroundColor White
Write-Host ""
Write-Host "Ou use no opencode: /continue init" -ForegroundColor Magenta
