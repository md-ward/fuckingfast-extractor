@echo off
setlocal
cd /d "%~dp0"

echo ===========================================
echo    FuckingFast Link Extractor Runner
echo ===========================================

python extract_links.py %*

if %ERRORLEVEL% NEQ 0 (
    echo [!] Extractor exited with an error.
) else (
    echo [*] Done.
)

pause
