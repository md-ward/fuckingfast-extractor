@echo off
setlocal
cd /d "%~dp0"

echo ===========================================
echo    FuckingFast Extractor Setup (Windows)
echo ===========================================

:: 1. Check for Python
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [!] Error: Python is not installed or not in PATH.
    echo     Download it from https://www.python.org/downloads/windows/
    echo     Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do echo [*] Found %%i

:: 2. Install curl_cffi (required to bypass Cloudflare)
echo [*] Installing required dependency: curl_cffi ...
python -m pip install curl_cffi --upgrade

if %ERRORLEVEL% NEQ 0 (
    echo [!] Failed to install curl_cffi. Try running this script as Administrator,
    echo     or install manually with: pip install curl_cffi
    pause
    exit /b 1
)

echo.
echo ===========================================
echo    Setup Complete!
echo    Run the tool by double-clicking run.bat
echo ===========================================
pause
