@echo off
rem Run Momento on Windows: double-click this file, or run  run_windows.bat --demo
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
    echo Python is not installed. Get it from https://www.python.org/downloads/
    echo and tick "Add python.exe to PATH" during setup.
    pause
    exit /b 1
)
python -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)"
if errorlevel 1 (
    echo Momento needs Python 3.10 or newer.
    python --version
    pause
    exit /b 1
)

if not exist .venv\Scripts\python.exe (
    echo First run: creating a virtual environment...
    python -m venv .venv
)
call .venv\Scripts\activate.bat
pip install --quiet -r requirements.txt

if "%~1"=="--demo" if not exist data\momento.db python seed.py
python main.py
