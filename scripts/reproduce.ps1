param([string]$BasePython = "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe")
. "$PSScriptRoot\local.ps1"
function Invoke-StudyPython {
    & $python @args
    if ($LASTEXITCODE -ne 0) {throw "Python failed: $args"}
}
if (!(Test-Path -LiteralPath $python)) {
    & $BasePython -m venv .venv
    if ($LASTEXITCODE -ne 0) {throw "venv failed"}
    Invoke-StudyPython -m pip install --only-binary=:all: -r requirements.txt
}
Invoke-StudyPython -m pip check
Invoke-StudyPython -m src.data.notebook_inventory
Invoke-StudyPython -m src.data.acquire
Invoke-StudyPython -m src.data.split
Invoke-StudyPython -m src.exploratory.stage01
Invoke-StudyPython -m src.exploratory.dictionary
Invoke-StudyPython -m unittest discover -s tests -v
