@echo off
title Jarvis Voice Assistant - Menu
color 0A

:MENU
cls
echo ========================================
echo    JARVIS VOICE ASSISTANT - MENU
echo ========================================
echo.
echo 1. Start Jarvis (Voice Mode)
echo 2. Install/Update Dependencies
echo 3. Run Diagnostic Test
echo 4. Test Imports
echo 5. View Command Reference
echo 6. Test Microphone
echo 7. Check System Requirements
echo 8. View Logs
echo 9. Clear Logs
echo 0. Exit
echo.
echo ========================================
set /p choice="Enter your choice (0-9): "

if "%choice%"=="1" goto START_JARVIS
if "%choice%"=="2" goto INSTALL_DEPS
if "%choice%"=="3" goto DIAGNOSTIC
if "%choice%"=="4" goto TEST_IMPORTS
if "%choice%"=="5" goto VIEW_COMMANDS
if "%choice%"=="6" goto TEST_MIC
if "%choice%"=="7" goto CHECK_REQUIREMENTS
if "%choice%"=="8" goto VIEW_LOGS
if "%choice%"=="9" goto CLEAR_LOGS
if "%choice%"=="0" goto EXIT
goto MENU

:START_JARVIS
cls
echo ========================================
echo    STARTING JARVIS
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    goto MENU
)

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
    echo Virtual environment created.
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Install/Update dependencies
echo Checking dependencies...
pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt

echo.
echo ========================================
echo Jarvis is starting...
echo Say "Jarvis" to activate!
echo ========================================
echo.

REM Run Jarvis
python JarvisAdvanced.py

deactivate
pause
goto MENU

:INSTALL_DEPS
cls
echo ========================================
echo    INSTALLING DEPENDENCIES
echo ========================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed
    pause
    goto MENU
)

if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

call .venv\Scripts\activate.bat
echo Installing/Updating packages...
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ========================================
echo Dependencies installed successfully!
echo ========================================
deactivate
pause
goto MENU

:DIAGNOSTIC
cls
echo ========================================
echo    RUNNING DIAGNOSTIC TEST
echo ========================================
echo.
call test_jarvis.bat
goto MENU

:TEST_IMPORTS
cls
echo ========================================
echo    TESTING IMPORTS
echo ========================================
echo.
python test_imports.py
pause
goto MENU

:VIEW_COMMANDS
cls
if exist "COMMANDS_REFERENCE.md" (
    type COMMANDS_REFERENCE.md
) else (
    echo Command reference file not found!
)
echo.
pause
goto MENU

:TEST_MIC
cls
echo ========================================
echo    MICROPHONE TEST
echo ========================================
echo.
echo Testing microphone...
echo Speak something when prompted.
echo.

if not exist ".venv" (
    python -m venv .venv
)

call .venv\Scripts\activate.bat
pip install --quiet SpeechRecognition pyaudio

python -c "import speech_recognition as sr; r = sr.Recognizer(); print('Listening...'); m = sr.Microphone(); audio = r.listen(m); print('You said:', r.recognize_google(audio))"

deactivate
pause
goto MENU

:CHECK_REQUIREMENTS
cls
echo ========================================
echo    SYSTEM REQUIREMENTS CHECK
echo ========================================
echo.

echo Checking Python...
python --version 2>nul
if errorlevel 1 (
    echo [X] Python NOT installed
) else (
    echo [OK] Python installed
)

echo.
echo Checking pip...
pip --version 2>nul
if errorlevel 1 (
    echo [X] pip NOT installed
) else (
    echo [OK] pip installed
)

echo.
echo Checking virtual environment...
if exist ".venv" (
    echo [OK] Virtual environment exists
) else (
    echo [!] Virtual environment not created yet
)

echo.
echo Checking required files...
if exist "JarvisAdvanced.py" (
    echo [OK] JarvisAdvanced.py found
) else (
    echo [X] JarvisAdvanced.py NOT found
)

if exist "requirements.txt" (
    echo [OK] requirements.txt found
) else (
    echo [X] requirements.txt NOT found
)

echo.
echo System Information:
echo -------------------
systeminfo | findstr /C:"OS Name" /C:"OS Version" /C:"System Type" /C:"Total Physical Memory"

echo.
pause
goto MENU

:VIEW_LOGS
cls
echo ========================================
echo    COMMAND LOGS
echo ========================================
echo.

if exist "command_log.json" (
    type command_log.json
    echo.
    echo ========================================
) else (
    echo No logs found yet.
    echo Logs will be created when you use Jarvis.
)

echo.
pause
goto MENU

:CLEAR_LOGS
cls
echo ========================================
echo    CLEAR LOGS
echo ========================================
echo.
echo Are you sure you want to clear all logs?
set /p confirm="Type YES to confirm: "

if /i "%confirm%"=="YES" (
    if exist "command_log.json" del command_log.json
    if exist "jarvis_notes.json" del jarvis_notes.json
    if exist "jarvis_reminders.json" del jarvis_reminders.json
    echo.
    echo Logs cleared successfully!
) else (
    echo Operation cancelled.
)

pause
goto MENU

:EXIT
cls
echo ========================================
echo    GOODBYE!
echo ========================================
echo.
echo Thank you for using Jarvis!
echo.
timeout /t 2 >nul
exit

