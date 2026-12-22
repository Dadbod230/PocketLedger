# PocketLedger

Christmas Collection 2026 — Built with Appy.py

## Run
Python 3.12 with Tkinter (no third-party Python packages). Run `python appy.py` from this folder, or use the launch script with Python on PATH. Optional Conda: `conda env create -f environment.yml`, then `conda activate pocketledger`. No Docker or network required after runtime installation.

## Use
Select a CSV with date (YYYY-MM-DD), description, amount (positive income, negative spending), optional category. Use one currency per file. Analyze groups by month and compares expenses to a monthly budget. Export creates a new JSON report. Sample CSV included. No bank connection or automatic categorization.

## Release status
Development candidate. Local functional and Linux GUI smoke tests; Windows/macOS not independently qualified. Python/Tk runtime not bundled. MIT license.

## Egg-Nogg & Appy.py
Minimal Space — Maximum Results. Independent modules, local execution, no Docker.
