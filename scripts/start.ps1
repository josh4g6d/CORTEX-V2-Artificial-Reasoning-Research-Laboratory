[CmdletBinding()]
param([int]$Port=8740,[int]$Threads=1,[string]$DataDir)
. (Join-Path $PSScriptRoot 'common.ps1')
$launch = @('-m','cortex','--port',"$Port",'--threads',"$Threads")
if ($DataDir) { $launch += @('--data-dir',[IO.Path]::GetFullPath($DataDir)) }
Write-Host "Open http://127.0.0.1:$Port when the server is ready. Ctrl+C stops the workstation."
Invoke-CortexPython -Arguments ($launch + 'serve')
