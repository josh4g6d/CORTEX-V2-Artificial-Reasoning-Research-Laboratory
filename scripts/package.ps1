param([string]$Output)
. (Join-Path $PSScriptRoot 'common.ps1')
$command=@('scripts/package.py')
if ($Output) { $command+=@('--output',[IO.Path]::GetFullPath($Output)) }
Invoke-CortexPython -Arguments $command
