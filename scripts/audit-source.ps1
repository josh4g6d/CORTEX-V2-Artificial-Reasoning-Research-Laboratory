param([string]$Cloc='cloc')
. (Join-Path $PSScriptRoot 'common.ps1')
Invoke-CortexPython -Arguments @('scripts/audit_source.py','--cloc',$Cloc)
