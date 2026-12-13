param([switch]$Verificar)
. "$PSScriptRoot\local.ps1"
function Invoke-StageThreePython {
    & $python @args
    if ($LASTEXITCODE -ne 0) { throw "Falha no Python da etapa 3 em $args" }
}
Invoke-StageThreePython -m pip check
if ($Verificar) {
    Invoke-StageThreePython -m src.stage03.replay
} else {
    Invoke-StageThreePython -m src.stage03.c1
    Invoke-StageThreePython -m src.stage03.c2
    Invoke-StageThreePython -m src.stage03.c3b
}
Invoke-StageThreePython -m src.stage03.figures
Invoke-StageThreePython -m src.stage03.report
Invoke-StageThreePython -m unittest discover -s tests -p test_stage03.py -v
