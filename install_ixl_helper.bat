@echo off
echo ==========================================
echo IXL Helper - Installation Script
echo ==========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not detected. Please install Python 3.8+
    echo Download: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/3] Python installed

REM Install dependencies
echo [2/3] Installing required packages...
pip install pillow pyautogui opencv-python pytesseract

if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)

echo [3/3] Dependencies installed successfully
echo.
echo ==========================================
echo Installation Complete!
echo ==========================================
echo.
echo Usage:
echo   1. Open IXL website and login
echo   2. Run: python ixl_simple_helper.py
echo   3. Select mode and start using
echo.
echo Screenshots will be saved to: ixl_screenshots folder
echo.
pause
