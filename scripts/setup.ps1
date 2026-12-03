param()
$ErrorActionPreference = 'Stop'
$ProjectRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$Venv = Join-Path $ProjectRoot '.venv313'
$Python = Join-Path $Venv 'Scripts\python.exe'
if (-not (Test-Path $Python)) {
  py -3.13 -m venv $Venv
}
& $Python -m pip install --upgrade pip
& $Python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.9.1+cpu
& $Python -m pip install -r (Join-Path $ProjectRoot 'requirements.txt')
Write-Host 'Setup complete. Run .\scripts\start.ps1'
