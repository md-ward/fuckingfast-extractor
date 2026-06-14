#!/bin/bash

# Navigate to the script's directory
cd "$(dirname "$0")"

echo "==========================================="
echo "   FuckingFast Link Extractor Runner"
echo "==========================================="

# Check if Python is installed
if command -v python &> /dev/null; then
    PYTHON_CMD="python"
elif command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
else
    echo "[!] Error: Python is not installed or not in PATH."
    exit 1
fi

# Run the extractor
# Passes any command line arguments to the python script
$PYTHON_CMD extract_links.py "$@"

if [ $? -eq 0 ]; then
    echo "[*] Done."
else
    echo "[!] Extractor exited with an error."
fi
