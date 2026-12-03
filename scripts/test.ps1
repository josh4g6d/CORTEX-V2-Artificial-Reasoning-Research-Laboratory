. (Join-Path $PSScriptRoot 'common.ps1')
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
Invoke-CortexPython -Arguments @('-m','unittest','discover','-s','tests','-p','test_*.py','-v')
