param([string]$Model='pythia-70m',[string]$Revision,[string]$Cache)
. (Join-Path $PSScriptRoot 'common.ps1')
if (-not $PSBoundParameters.ContainsKey('Revision')) { $Revision='main' }
Invoke-CortexPython -Arguments @('-m','pip','install','-r','requirements-models.txt')
$command=@('-m','cortex.adapters','download',$Model,'--revision',$Revision)
if ($Cache) { $command+=@('--cache',[IO.Path]::GetFullPath($Cache)) }
Invoke-CortexPython -Arguments $command
