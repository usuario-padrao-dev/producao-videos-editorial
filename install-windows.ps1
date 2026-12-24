# Instalador Windows — Plugin Antigravity: producao-videos-editorial
# Copia ou instala o plugin diretamente na pasta global do Antigravity no Windows:
#   %USERPROFILE%\.gemini\config\plugins\producao-videos-editorial

$ErrorActionPreference = "Stop"

$PluginName = "producao-videos-editorial"
$TargetRoot = Join-Path $env:USERPROFILE ".gemini\config\plugins"
$TargetDir  = Join-Path $TargetRoot $PluginName
$SourceDir  = Split-Path -Parent $MyInvocation.MyCommand.Path

Write-Host "=== Instalando plugin '$PluginName' no escopo global do Windows ===" -ForegroundColor Cyan
New-Item -ItemType Directory -Force -Path $TargetRoot | Out-Null

if (Test-Path $TargetDir) {
    Write-Host "Atualizando instalação existente em: $TargetDir" -ForegroundColor Yellow
    Remove-Item -Recurse -Force $TargetDir
}

New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null

# Copia todos os arquivos do plugin (ignorando .git)
Get-ChildItem -Path $SourceDir -Force | Where-Object { $_.Name -ne ".git" } | ForEach-Object {
    Copy-Item -Path $_.FullName -Destination $TargetDir -Recurse -Force
}

# Ajusta hooks.json automaticamente para o executável Python disponível no Windows (python vs python3)
$HooksFile = Join-Path $TargetDir "hooks.json"
if (Test-Path $HooksFile) {
    $PyCmd = $null
    if (Get-Command python -ErrorAction SilentlyContinue) {
        $PyCmd = "python"
    } elseif (Get-Command python3 -ErrorAction SilentlyContinue) {
        $PyCmd = "python3"
    }
    if ($PyCmd -and $PyCmd -ne "python3") {
        $Content = Get-Content -Path $HooksFile -Raw -Encoding UTF8
        $Content = $Content -replace '"command":\s*"python3\s+', "`"command`": `"$PyCmd "
        Set-Content -Path $HooksFile -Value $Content -Encoding UTF8 -NoNewline
        Write-Host "hooks.json ajustado automaticamente para usar '$PyCmd'." -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "Plugin instalado com sucesso em:" -ForegroundColor Green
Write-Host "  $TargetDir" -ForegroundColor White
Write-Host ""
Write-Host "Reinicie ou abra uma nova conversa no Antigravity para ativar o plugin globalmente." -ForegroundColor Cyan
