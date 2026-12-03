$ErrorActionPreference = 'Stop'
$ProjectRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$PythonExe = Join-Path $ProjectRoot '.venv313\Scripts\python.exe'

function Invoke-CortexPython {
    param([Parameter(ValueFromRemainingArguments=$true)][string[]]$Arguments)
    if (-not (Test-Path -LiteralPath $PythonExe)) {
        throw 'The project environment is missing. Run .\scripts\setup.ps1 first.'
    }
    Push-Location -LiteralPath $ProjectRoot
    try {
        & $PythonExe @Arguments
        if ($LASTEXITCODE -ne 0) { throw "CORTEX exited with code $LASTEXITCODE." }
    }
    finally { Pop-Location }
}
