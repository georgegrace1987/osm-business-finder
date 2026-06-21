param(
    [switch]$OpenBrowser = $true
)

$repoRoot = Split-Path -Parent $PSScriptRoot
$backendDir = Join-Path $repoRoot "backend"
$frontendDir = Join-Path $repoRoot "frontend"
$pythonExe = "C:\Users\georg\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
$browserUrl = "http://localhost:5173"

Start-Process powershell.exe -ArgumentList @(
    "-NoExit",
    "-Command",
    "Set-Location '$backendDir'; & '$pythonExe' -m uvicorn app.main:app --reload --port 8000"
)

Start-Process powershell.exe -ArgumentList @(
    "-NoExit",
    "-Command",
    "Set-Location '$frontendDir'; npm.cmd run dev"
)

if ($OpenBrowser) {
    Start-Process $browserUrl
}
