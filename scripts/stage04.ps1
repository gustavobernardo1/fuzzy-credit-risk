param([switch]$ObterBase)
. "$PSScriptRoot/local.ps1"
if (-not (Test-Path -LiteralPath $python)) { throw "Crie a .venv local conforme LEIA_ME.md." }
if ($ObterBase) {
    $file = (Get-Content -Encoding UTF8 -Raw data/metadata/stage02_sources.json | ConvertFrom-Json).datasets.uci_default_credit_card.files.'default_of_credit_card_clients.csv'
    if (-not (Test-Path -LiteralPath $file.path)) {
        $tmp = Join-Path $env:TEMP ([guid]::NewGuid().ToString()+'.csv')
        curl.exe --fail --location --proto '=https' --proto-redir '=https' --output $tmp $file.url
        if ($LASTEXITCODE -ne 0) { throw "Falha no download oficial." }
        if ((Get-FileHash -Algorithm SHA256 -LiteralPath $tmp).Hash -ne $file.sha256) { throw "SHA-256 divergente. Nao usar o arquivo." }
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $file.path) | Out-Null
        [IO.File]::Copy($tmp, (Join-Path $PWD $file.path), $false)
        (Get-Item -LiteralPath $file.path).IsReadOnly = $true
        Remove-Item -LiteralPath $tmp
    }
}
& $python -m src.stage04.executar
if ($LASTEXITCODE -ne 0) { throw "Erro de execucao." }
& $python scripts/stage04_tabelas.py
if ($LASTEXITCODE -ne 0) { throw "Erro nas tabelas." }
& $python scripts/stage04_fontes.py
if ($LASTEXITCODE -ne 0) { throw "Erro no registro documental." }
& $python -m unittest discover -s tests -p test_stage04.py -v
if ($LASTEXITCODE -ne 0) { throw "Erro de verificacao." }
