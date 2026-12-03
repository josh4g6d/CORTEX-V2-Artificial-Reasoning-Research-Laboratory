param([string]$Preset='Nano-Micro',[int]$Repeats=7,[int]$Threads=1,[string]$Output)
. (Join-Path $PSScriptRoot 'common.ps1')
$command=@('-m','cortex','--threads',"$Threads")
if ($Output) { $command+=@('--out',[IO.Path]::GetFullPath($Output)) }
Invoke-CortexPython -Arguments ($command + @('benchmark','--preset',$Preset,'--repeats',"$Repeats"))
