param([int]$Port=8740,[string]$Preset='Nano-Micro',[int]$Steps=50,[int]$Seed=42,[int]$Modulus=17,[string]$Family='modular_addition')
. (Join-Path $PSScriptRoot 'common.ps1')
Invoke-CortexPython -Arguments @('-m','cortex','--port',"$Port",'train','--preset',$Preset,'--steps',"$Steps",'--seed',"$Seed",'--modulus',"$Modulus",'--family',$Family)
