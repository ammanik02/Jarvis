@echo off
title Jarvis - Diagnostic Test
color 0E

echo ========================================
echo    JARVIS DIAGNOSTIC TEST
echo ========================================
echo.

echo [1/5] Checking Python installation...
python --version 2>&1
if errorlevel 1 (
    echo [FAIL] Python not found!
    echo Please install Python from https://www.python.org/
    goto END
) else (
    echo [OK] Python is installed
)
echo.

echo [2/5] Checking pip...
pip --version 2>&1
if errorlevel 1 (
    echo [FAIL] pip not found!
    goto END
) else (
    echo [OK] pip is installed
)
echo.

echo [3/5] Checking main script...
if exist "JarvisAdvanced.py" (
    echo [OK] JarvisAdvanced.py found
) else (
    echo [FAIL] JarvisAdvanced.py not found!
    goto END
)
echo.

echo [4/5] Checking requirements file...
if exist "requirements.txt" (
    echo [OK] requirements.txt found
) else (
    echo [FAIL] requirements.txt not found!
    goto END
)
echo.

echo [5/5] Testing Python imports...
python -c "import sys; print('[OK] Python can run scripts')" 2>&1
if errorlevel 1 (
    echo [FAIL] Python cannot run scripts
    goto END
)
echo.

echo ========================================
echo    ALL CHECKS PASSED!
echo ========================================
echo.
echo Now testing critical imports...
echo.

python -c "import pyttsx3; print('[OK] pyttsx3 installed')" 2>&1
if errorlevel 1 (
    echo [MISSING] pyttsx3 - Text-to-speech library
    set MISSING=1
)

python -c "import speech_recognition; print('[OK] speech_recognition installed')" 2>&1
if errorlevel 1 (
    echo [MISSING] speech_recognition - Voice recognition library
    set MISSING=1
)

python -c "import requests; print('[OK] requests installed')" 2>&1
if errorlevel 1 (
    echo [MISSING] requests - HTTP library
    set MISSING=1
)

echo.
if defined MISSING (
    echo ========================================
    echo Some dependencies are missing!
    echo ========================================
    echo.
    echo Would you like to install them now? (Y/N)
    set /p install="Enter choice: "
    if /i "%install%"=="Y" (
        echo.
        echo Installing dependencies...
        pip install -r requirements.txt
        echo.
        echo Installation complete!
    )
) else (
    echo ========================================
    echo All dependencies are installed!
    echo ========================================
)

echo.
echo ========================================
echo Would you like to start Jarvis now? (Y/N)
set /p start="Enter choice: "
if /i "%start%"=="Y" (
    echo.
    echo Starting Jarvis...
    echo.
    python JarvisAdvanced.py
)

:END
echo.
echo ========================================
echo Press any key to exit...
pause >nul
