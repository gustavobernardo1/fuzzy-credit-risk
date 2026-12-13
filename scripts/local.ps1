$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
foreach ($dir in 'tmp','pip','mpl','uv','xdg') {
    New-Item -Force -ItemType Directory -Path ".cache/$dir" | Out-Null
}
$env:TEMP = $env:TMP = $env:TMPDIR = "$PWD\.cache\tmp"
$env:PIP_CACHE_DIR = "$PWD\.cache\pip"
$env:UV_CACHE_DIR = "$PWD\.cache\uv"
$env:MPLCONFIGDIR = "$PWD\.cache\mpl"
$env:XDG_CACHE_HOME = "$PWD\.cache\xdg"
$env:PYTHONUTF8 = '1'
$env:PYTHONNOUSERSITE = '1'
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:PIP_DISABLE_PIP_VERSION_CHECK = '1'
$env:OPENBLAS_NUM_THREADS = $env:OMP_NUM_THREADS = $env:MKL_NUM_THREADS = '1'
$python = "$PWD\.venv\Scripts\python.exe"
