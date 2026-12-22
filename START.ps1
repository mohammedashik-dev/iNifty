# NIFTY50 Strategy Tester - PowerShell Launcher

Write-Host ""
Write-Host "======================================================================"
Write-Host "NIFTY50 STRATEGY TESTER - UNIFIED SERVICE" -ForegroundColor Cyan
Write-Host "======================================================================"
Write-Host ""

# Activate virtual environment
if (Test-Path ".\.venv\Scripts\Activate.ps1") {
    Write-Host "[*] Activating Python environment..." -ForegroundColor Yellow
    & ".\.venv\Scripts\Activate.ps1"
    Write-Host ""
} else {
    Write-Host "[!] Virtual environment not found" -ForegroundColor Red
    Write-Host "    Create with: python -m venv .venv"
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

# Check launcher exists
if (-not (Test-Path "launcher.py")) {
    Write-Host "[!] launcher.py not found" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Run launcher
Write-Host "[*] Starting NIFTY50 Strategy Tester..." -ForegroundColor Green
Write-Host ""
python launcher.py

Read-Host "Press Enter to exit"
