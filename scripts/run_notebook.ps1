$ErrorActionPreference = 'Stop'
Set-Location "$PSScriptRoot\.."

if (-not (Test-Path ".venv\Scripts\Activate.ps1")) {
    throw "Virtual environment not found. Run scripts/setup.ps1 first."
}

.\.venv\Scripts\Activate.ps1
python -m src.sp500_bonds_sr1zq.runner
