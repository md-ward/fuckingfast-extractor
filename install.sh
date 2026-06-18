#!/bin/bash

# FuckingFast Extractor Installer
# This script ensures Python is installed and installs required dependencies.

echo "==========================================="
echo "   FuckingFast Extractor Setup"
echo "==========================================="

# 1. Check for Python
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "[!] Error: Python is not installed. Please install Python 3 to use this tool."
    echo "    Ubuntu/Debian: sudo apt install python3 python3-pip"
    echo "    macOS:         brew install python"
    exit 1
fi

echo "[*] Found Python: $($PYTHON_CMD --version)"

# 2. Install curl_cffi (required to bypass Cloudflare)
echo "[*] Installing required dependency: curl_cffi ..."
$PYTHON_CMD -m pip install curl_cffi --upgrade

if [ $? -ne 0 ]; then
    echo "[!] Failed to install curl_cffi."
    echo "    Try manually: pip install curl_cffi"
    exit 1
fi

echo "[*] curl_cffi installed successfully."

echo "==========================================="
echo "   Setup Complete!"
echo "   Run the tool using: ./run.sh"
echo "==========================================="
