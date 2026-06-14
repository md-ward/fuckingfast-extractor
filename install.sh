#!/bin/bash

# FuckingFast Extractor Installer
# This script ensures Python is installed and sets up the environment.

echo "==========================================="
echo "   FuckingFast Extractor Setup"
echo "==========================================="

# 1. Check for Python
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "[!] Error: Python is not installed. Please install Python to use this tool."
    exit 1
fi

echo "[*] Found Python: $($PYTHON_CMD --version)"

# 2. Check for curl (required by the script)
if ! command -v curl &> /dev/null; then
    echo "[!] Warning: 'curl' was not found. This script requires curl to bypass simple bot protection."
    echo "    On Windows, curl is usually built-in. On Linux, run: sudo apt install curl"
else
    echo "[*] Found curl: $(curl --version | head -n 1)"
fi

# 3. Setup Virtual Environment (Optional but recommended for GitHub projects)
echo "[*] Setting up virtual environment..."
$PYTHON_CMD -m venv venv
if [ $? -eq 0 ]; then
    echo "[*] Virtual environment created in ./venv"
    echo "[*] To activate: source venv/bin/Scripts/activate (Windows) or source venv/bin/activate (Linux)"
else
    echo "[!] Could not create virtual environment. Continuing with system Python..."
fi

# 4. Install requirements (currently none, but good practice)
if [ -f "requirements.txt" ]; then
    echo "[*] Installing dependencies from requirements.txt..."
    ./venv/bin/pip install -r requirements.txt
else
    echo "[*] No external dependencies needed. Using Python standard library."
fi

echo "==========================================="
echo "   Setup Complete!"
echo "   Run the tool using: ./run.sh"
echo "==========================================="
