param([string]$Question='M01',[string]$Mode='detailed',[string]$Preset='Nano-Micro',[int]$Port=8740,[int]$Seed=42,[string]$Checkpoint)
. (Join-Path $PSScriptRoot 'common.ps1')
$command=@('-m','cortex','--port',"$Port",'run',$Question,'--preset',$Preset,'--mode',$Mode,'--seed',"$Seed")
if ($Checkpoint) { $command+=@('--checkpoint',$Checkpoint) }
Invoke-CortexPython -Arguments $command
