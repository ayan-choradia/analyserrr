$ErrorActionPreference = 'Stop'

Set-Location "$PSScriptRoot\.."

if (-not (Test-Path ".venv")) {
    python -m venv .venv
}

.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m ipykernel install --user --name sp500-bonds-sr1zq --display-name "Python (sp500-bonds-sr1zq)"

Write-Host "Setup complete." -ForegroundColor Green
