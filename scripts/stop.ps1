[CmdletBinding()]
param([string]$DataDir)
. (Join-Path $PSScriptRoot 'common.ps1')
$command = @('-m','cortex')
if ($DataDir) { $command += @('--data-dir',[IO.Path]::GetFullPath($DataDir)) }
Invoke-CortexPython -Arguments ($command + 'stop')
