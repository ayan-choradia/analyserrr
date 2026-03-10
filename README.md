# S&P 500 vs US Treasury Futures vs SR1-ZQ Analysis

This repository contains a complete, GitHub-ready project for analyzing relationships across:

- **ES** (S&P 500 E-mini futures)
- **ZT / ZF / ZN / ZB** (2Y, 5Y, 10Y, 30Y Treasury futures)
- **SR1-ZQ interproduct spread** (using robust proxy series)

## Project Structure

- `sp500_bonds_analysis.ipynb` — full notebook analysis
- `src/sp500_bonds_sr1zq/runner.py` — executes notebook and exports HTML report
- `scripts/setup.ps1` — creates venv and installs dependencies
- `scripts/run_notebook.ps1` — runs full notebook and generates outputs
- `scripts/init_git.ps1` — initializes git and creates first commit
- `outputs/` — generated executed notebook + HTML (created when running)
- `.github/workflows/ci.yml` — basic dependency smoke-check CI

## Quick Start (Windows PowerShell)

1. Open PowerShell in the project folder
2. Run setup:

	`./scripts/setup.ps1`

3. Open and run notebook manually in Jupyter/VS Code, or run full automated execution:

	`./scripts/run_notebook.ps1`

## Push to GitHub

1. Initialize and commit:

	`./scripts/init_git.ps1`

2. Add your remote and push:

	`git remote add origin <your-repo-url>`

	`git branch -M main`

	`git push -u origin main`

## Notes

- Data source: Yahoo Finance (`yfinance`)
- Event windows included: COVID, inflation surge, Fed hikes, Ukraine war, SVB crisis, Israel-Hamas conflict
- Analysis includes rolling correlations, regime analysis, regression diagnostics, and Granger causality
