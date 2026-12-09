#!/usr/bin/env bash
# Run Momento on Linux:  bash run_linux.sh
set -e
cd "$(dirname "$0")"

if ! command -v python3 >/dev/null; then
    echo "python3 is not installed."; exit 1
fi
if ! python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)'; then
    echo "Momento needs Python 3.10 or newer. You have: $(python3 --version)"; exit 1
fi
if ! python3 -c "import tkinter" 2>/dev/null; then
    echo "Tkinter (Python's GUI library) is missing. Install it, then run this again:"
    echo "  Ubuntu/Debian/Mint: sudo apt install python3-tk python3-venv"
    echo "  Fedora:             sudo dnf install python3-tkinter"
    echo "  Arch/Manjaro:       sudo pacman -S tk"
    exit 1
fi

if [ ! -d .venv-linux ]; then
    echo "First run: creating a virtual environment..."
    python3 -m venv .venv-linux
fi
. .venv-linux/bin/activate
pip install --quiet -r requirements.txt

if [ ! -f data/momento.db ] && [ "$1" = "--demo" ]; then
    python seed.py
fi
python main.py
