$ErrorActionPreference = 'Stop'
Set-Location "$PSScriptRoot\.."

if (-not (Test-Path ".git")) {
    git init
}

git add .
git commit -m "Initial commit: ES vs Bonds vs SR1-ZQ analysis project"
Write-Host "Git repository initialized and initial commit created." -ForegroundColor Green
