# Jarvis Troubleshooting Guide

## Common Issues and Solutions

### 🎤 Microphone Issues

#### Problem: Jarvis can't hear me
**Solutions:**
1. Check if microphone is properly connected
2. Go to Windows Settings > Privacy > Microphone
3. Enable microphone access for apps
4. Test microphone in Windows Sound settings
5. Reduce background noise
6. Speak closer to the microphone

#### Problem: "No module named 'pyaudio'" error
**Solutions:**
```bash
# Method 1: Using pip
pip install pyaudio

# Method 2: If above fails, use pipwin
pip install pipwin
pipwin install pyaudio

# Method 3: Download wheel file
# Visit: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
# Download appropriate .whl file and install:
pip install PyAudio‑0.2.11‑cp39‑cp39‑win_amd64.whl
```

### 🔊 Speech Output Issues

#### Problem: Jarvis not speaking
**Solutions:**
1. Check system volume
2. Verify speakers/headphones are connected
3. Test with: `python -c "import pyttsx3; engine = pyttsx3.init(); engine.say('test'); engine.runAndWait()"`
4. Try reinstalling pyttsx3: `pip uninstall pyttsx3 && pip install pyttsx3`

#### Problem: Robotic or unclear voice
**Solutions:**
1. Adjust speech rate in code (default is 180)
2. Try different voice engines
3. Install additional TTS voices in Windows

### 🌐 Internet & API Issues

#### Problem: Weather not working
**Solutions:**
1. Check internet connection
2. Verify API key is correct in `JarvisAdvanced.py`
3. Get free API key from: https://openweathermap.org/api
4. Check API quota/limits

#### Problem: News not loading
**Solutions:**
1. Get API key from: https://newsapi.org
2. Add key to `JarvisAdvanced.py`
3. Check internet connection
4. Verify API quota

#### Problem: "No internet connection" error
**Solutions:**
1. Check WiFi/Ethernet connection
2. Test with: `ping 8.8.8.8`
3. Disable VPN temporarily
4. Check firewall settings

### 📦 Installation Issues

#### Problem: "Python not found" error
**Solutions:**
1. Install Python from: https://www.python.org/downloads/
2. During installation, check "Add Python to PATH"
3. Restart command prompt after installation
4. Verify with: `python --version`

#### Problem: pip install fails
**Solutions:**
```bash
# Update pip
python -m pip install --upgrade pip

# Use --user flag
pip install --user -r requirements.txt

# Try with administrator privileges
# Right-click Command Prompt > Run as Administrator
pip install -r requirements.txt
```

#### Problem: Virtual environment issues
**Solutions:**
```bash
# Delete and recreate
rmdir /s .venv
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 🎯 Recognition Issues

#### Problem: Commands not recognized
**Solutions:**
1. Speak clearly and slowly
2. Reduce background noise
3. Check internet (Google Speech Recognition needs internet)
4. Try rephrasing the command
5. Say "help" to hear available commands

#### Problem: Wrong language detected
**Solutions:**
1. Say "Switch to English" or "Switch to Hindi"
2. Check `current_language` variable in code
3. Speak in the selected language

### 💻 System-Specific Issues

#### Problem: Applications won't open
**Solutions:**
1. Verify application is installed
2. Check application path in code
3. Run as Administrator
4. Update application paths in `open_application()` function

#### Problem: Music won't play
**Solutions:**
1. Check music folder path (default: `C:\Music`)
2. Update path in code if different
3. Ensure music files are in supported formats (.mp3, .wav, .flac)
4. Check file permissions

#### Problem: Screenshot not saving
**Solutions:**
1. Check write permissions in current directory
2. Install/reinstall pyautogui: `pip install --upgrade pyautogui`
3. Try running as Administrator

### 🔐 Permission Issues

#### Problem: "Access Denied" errors
**Solutions:**
1. Run Command Prompt as Administrator
2. Check folder permissions
3. Disable antivirus temporarily
4. Add Python to antivirus exceptions

#### Problem: Can't empty recycle bin
**Solutions:**
1. Install winshell: `pip install winshell`
2. Run as Administrator
3. Manually empty recycle bin first

### 📱 Feature-Specific Issues

#### Problem: QR code not generating
**Solutions:**
```bash
pip install qrcode[pil]
pip install Pillow
```

#### Problem: Speed test fails
**Solutions:**
1. Check internet connection
2. Reinstall: `pip install speedtest-cli`
3. Try manual test: `speedtest-cli`

#### Problem: Location not working
**Solutions:**
1. Check internet connection
2. Enable location services in Windows
3. Reinstall: `pip install geocoder`

#### Problem: Translation not working
**Solutions:**
```bash
# Reinstall googletrans
pip uninstall googletrans
pip install googletrans==4.0.0rc1
```

### 🐛 General Debugging

#### Enable Debug Mode
Add this at the start of your command:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

#### Check Logs
View command logs:
```bash
type command_log.json
```

#### Test Individual Components
```python
# Test speech recognition
python -c "import speech_recognition as sr; print('OK')"

# Test TTS
python -c "import pyttsx3; print('OK')"

# Test internet
python -c "import requests; print(requests.get('https://google.com').status_code)"
```

### 📞 Still Having Issues?

1. Check Python version: `python --version` (3.7+ required)
2. Check pip version: `pip --version`
3. Reinstall all dependencies: `pip install -r requirements.txt --force-reinstall`
4. Try running the menu: `run_jarvis_menu.bat` > Option 5 (Check Requirements)
5. Review error messages carefully
6. Search error message online
7. Check if antivirus is blocking Python

### 🔄 Complete Reset

If nothing works, try a complete reset:
```bash
# 1. Delete virtual environment
rmdir /s .venv

# 2. Delete log files
del command_log.json
del jarvis_notes.json
del jarvis_reminders.json

# 3. Reinstall everything
python -m venv .venv
.venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt

# 4. Run Jarvis
python JarvisAdvanced.py
```

### 💡 Performance Tips

1. Close unnecessary applications
2. Use wired microphone for better recognition
3. Ensure stable internet connection
4. Keep Python and packages updated
5. Run on SSD for faster performance
6. Disable unnecessary features in config

### 🆘 Emergency Commands

If Jarvis is stuck:
- Press `Ctrl + C` to stop
- Say "Exit" or "Goodbye"
- Close the command prompt window

### 📝 Reporting Issues

When reporting issues, include:
1. Python version
2. Windows version
3. Error message (full text)
4. Steps to reproduce
5. What you've already tried
