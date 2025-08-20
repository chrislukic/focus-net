@echo off
echo Installing Focus Net...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://python.org
    pause
    exit /b 1
)

echo Python found. Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Installation complete!
echo.
echo To use Focus Net:
echo   python focus_net.py --help
echo   python focus_net.py block --list social --duration 25
echo.
echo Note: You may need to run as Administrator to modify the hosts file.
echo.
pause
