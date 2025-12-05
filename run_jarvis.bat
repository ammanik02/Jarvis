@echo off
title Jarvis Voice Assistant
color 0A

echo ========================================
echo    JARVIS VOICE ASSISTANT
echo ========================================
echo.
echo Starting Jarvis...
echo.

REM Check if Python is installed
python --version 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo Python found!
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        echo.
        pause
        exit /b 1
    )
    echo Virtual environment created successfully!
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
if exist ".venv\Scripts\activate.bat" (
    call .venv\Scripts\activate.bat
) else (
    echo ERROR: Virtual environment activation script not found
    echo.
    pause
    exit /b 1
)

REM Install required packages
echo.
echo Installing/Updating dependencies...
echo This may take a few minutes on first run...
echo.

python -m pip install --upgrade pip
pip install pyttsx3 SpeechRecognition pywhatkit requests psutil gtts playsound wikipedia-api pyautogui qrcode Pillow speedtest-cli geocoder pyjokes PyPDF2

echo.
echo ========================================
echo Dependencies installed!
echo Jarvis is starting...
echo ========================================
echo.
echo Say "Jarvis" to activate the assistant
echo Press Ctrl+C to exit
echo.

REM Run the Jarvis script
python JarvisAdvanced.py

REM Deactivate virtual environment on exit
deactivate

echo.
echo ========================================
echo Jarvis has stopped
echo ========================================
echo.
pause
