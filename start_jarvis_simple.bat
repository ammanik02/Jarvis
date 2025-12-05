@echo off
title Jarvis - Simple Start
color 0A

echo ========================================
echo    JARVIS - SIMPLE START
echo ========================================
echo.

REM Just run Python directly without virtual environment
echo Checking Python...
python --version
if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed!
    echo.
    echo Please install Python from: https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo.
echo Starting Jarvis...
echo If you see errors, run: pip install -r requirements.txt
echo.
echo ========================================
echo.

REM Run Jarvis directly
python JarvisAdvanced.py

echo.
echo ========================================
echo Jarvis stopped
echo ========================================
echo.
echo If you saw errors above, try:
echo 1. Run test_imports.py to check dependencies
echo 2. Run: pip install -r requirements.txt
echo 3. Check if microphone is connected
echo.
pause
