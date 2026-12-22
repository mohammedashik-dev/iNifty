@echo off
REM NIFTY50 Strategy Tester - Windows Launcher
REM This script starts the unified service

cls
echo.
echo ======================================================================
echo  NIFTY50 STRATEGY TESTER - UNIFIED SERVICE
echo ======================================================================
echo.

REM Activate virtual environment
if exist ".venv\Scripts\activate.bat" (
    echo [*] Activating Python environment...
    call .venv\Scripts\activate.bat
    echo.
) else (
    echo [!] Virtual environment not found
    echo     Create with: python -m venv .venv
    echo.
    pause
    exit /b 1
)

REM Check if launcher exists
if not exist "launcher.py" (
    echo [!] launcher.py not found
    pause
    exit /b 1
)

REM Run CLI
echo [*] Starting NIFTY50 Strategy Tester...
echo.
python cli.py

pause
