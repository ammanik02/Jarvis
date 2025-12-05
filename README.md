# Jarvis Advanced Voice Assistant

A powerful voice-activated AI assistant with bilingual support (English & Hindi) and extensive features.

## Features

### Core Features
- 🎤 Voice recognition with wake word activation ("Jarvis")
- 🔊 Text-to-speech in English and Hindi
- 🌐 Bilingual support (English/Hindi)
- 📝 Command logging

### Information & Services
- 🌤️ Weather information for any city
- 📰 Latest news headlines
- 🔍 Web search (Google)
- 📚 Wikipedia search
- 🧮 Calculator
- ⏰ Time and date

### System Control
- 💻 System health monitoring (CPU, Memory, Disk, Battery)
- 🌐 Internet connectivity check
- 📸 Screenshot capture
- 🔊 Volume control (up/down/mute)
- 🔌 Shutdown/Restart system
- 🚀 Open applications (Notepad, Calculator, Paint, Chrome, Edge)

### Productivity
- 📝 Save and read notes
- ⏰ Set reminders
- 🎵 Play music from your library
- 🌐 Open websites (YouTube, Google, Gmail, GitHub)

### Entertainment
- 😂 Tell jokes (powered by pyjokes)
- 🎵 Play random music
- 🎲 Flip coin
- 🎲 Roll dice
- 📚 Random facts
- 💭 Inspirational quotes

### Advanced Features
- 📍 Get current location
- 🚀 Internet speed test
- 🔲 Generate QR codes
- 💱 Currency converter
- 🌐 Get IP address (local & public)
- 💰 Cryptocurrency prices (Bitcoin, Ethereum)
- 🌍 Text translation (multiple languages)
- 📄 Read PDF files
- ⏰ Set alarms
- 🔐 Password generator
- 🔋 Battery alerts
- 🗑️ Empty recycle bin
- 🔒 Lock screen
- 📁 Create folders
- 💻 Detailed system information

## Installation

### Prerequisites
- Python 3.7 or higher
- Microphone for voice input
- Internet connection (for some features)

### Quick Start (Windows)
1. Double-click `run_jarvis.bat`
2. The script will automatically:
   - Create a virtual environment
   - Install all dependencies
   - Start Jarvis

### Manual Installation
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Run Jarvis
python JarvisAdvanced.py
```

## Configuration

### API Keys (Optional but Recommended)
Edit `JarvisAdvanced.py` and add your API keys for enhanced features:

```python
API_KEY = "your_openweathermap_api_key_here"  # Get from https://openweathermap.org/api
NEWS_API_KEY = "your_newsapi_key_here"  # Get from https://newsapi.org
EXCHANGE_API_KEY = "your_exchangerate_api_key_here"  # Get from https://exchangerate-api.com
```

**Note:** Most features work without API keys. Currency conversion and some services use free APIs that don't require keys.

### Music Folder
By default, Jarvis looks for music in `C:\Music`. Change this path in the code if needed.

## Usage

### Wake Word
Say **"Jarvis"** to activate the assistant, then give your command.

### Available Commands

#### Language
- "Switch to Hindi" / "हिंदी में बात करो"
- "Switch to English" / "अंग्रेजी में बात करो"

#### Information
- "What's the time?"
- "What's the date?"
- "What's the weather?" / "Weather in [city]"
- "Tell me the news"
- "Search for [query]"
- "Wikipedia [topic]"
- "Calculate [expression]"

#### System
- "System status" / "System health"
- "Check internet connection"
- "Take a screenshot"
- "Volume up/down/mute"
- "Shutdown/Restart"

#### Applications & Websites
- "Open YouTube/Google/Gmail/GitHub"
- "Open Notepad/Calculator/Paint/Chrome/Edge"

#### Productivity
- "Make a note" (then speak your note)
- "Read my notes"
- "Play music"

#### Entertainment
- "Tell me a joke"
- "Flip a coin"
- "Roll dice"
- "Tell me a fact"
- "Give me a quote" / "Inspire me"

#### Advanced Features
- "Where am I?" / "My location"
- "Speed test" / "Test internet speed"
- "Generate QR code" (then speak the data)
- "System information"
- "Convert 100 USD to INR" (currency conversion)
- "What's my IP address?"
- "Bitcoin price" / "Ethereum price"
- "Translate [text] to Hindi/Spanish/French"
- "Generate password"
- "Check battery"
- "Empty recycle bin"
- "Lock screen"
- "Create folder" (then speak folder name)
- "Set alarm for 14:30"

#### Help & Exit
- "Help" - List available commands
- "Exit" / "Goodbye" - Close Jarvis

## Troubleshooting

### Microphone Issues
- Ensure your microphone is properly connected
- Check Windows sound settings
- Grant microphone permissions to Python

### PyAudio Installation Error
If PyAudio fails to install:
```bash
pip install pipwin
pipwin install pyaudio
```

### Speech Recognition Not Working
- Check internet connection (Google Speech Recognition requires internet)
- Speak clearly near the microphone
- Reduce background noise

## 📁 Project Files

### Main Files
- `JarvisAdvanced.py` - Main voice assistant (77+ features)
- `run_jarvis.bat` - Quick start (double-click to run)
- `run_jarvis_menu.bat` - Interactive menu with options
- `requirements.txt` - All dependencies
- `config.json` - Configuration settings

### Documentation
- `README.md` - This file
- `COMMANDS_REFERENCE.md` - Complete command list
- `FEATURES.md` - Detailed feature breakdown (77+ features)
- `TROUBLESHOOTING.md` - Solutions to common issues

### Generated Files
- `command_log.json` - Logs all commands
- `jarvis_notes.json` - Stores your notes
- `jarvis_reminders.json` - Stores reminders
- `screenshot_*.png` - Screenshots
- `qrcode.png` - Generated QR codes

## 🎯 Quick Start Options

### Option 1: Diagnostic Test (RECOMMENDED FIRST TIME)
Double-click `test_jarvis.bat` - Tests everything and installs dependencies

### Option 2: Simple Start
Double-click `start_jarvis_simple.bat` - Direct start with error messages

### Option 3: Full Start
Double-click `run_jarvis.bat` - Creates virtual environment and installs dependencies

### Option 4: Menu System
Double-click `run_jarvis_menu.bat` for:
- Start Jarvis
- Install dependencies
- Run diagnostics
- Test imports
- View commands
- Test microphone
- Check system requirements
- View/clear logs

## ⚠️ If Window Closes Immediately

If the batch file opens and closes immediately:

1. **Run the diagnostic test first:**
   ```
   Double-click: test_jarvis.bat
   ```

2. **Check if Python is installed:**
   ```
   Open Command Prompt and type: python --version
   ```

3. **Install dependencies manually:**
   ```
   pip install -r requirements.txt
   ```

4. **Test imports:**
   ```
   python test_imports.py
   ```

5. **Check for errors:**
   ```
   python JarvisAdvanced.py
   ```
   This will show any error messages

## 📊 Statistics

- **Total Features:** 77+
- **Voice Commands:** 50+
- **Supported Languages:** 2 (English, Hindi)
- **Applications Controlled:** 10+
- **Web Services:** 15+
- **Dependencies:** 18 libraries

## 🆘 Need Help?

- Say "Help" to Jarvis for available commands
- Check `COMMANDS_REFERENCE.md` for complete command list
- Read `TROUBLESHOOTING.md` for common issues
- View `FEATURES.md` for detailed feature breakdown

## 🔄 Updates & Improvements

### Version 2.0 Features
- 50+ new voice commands
- QR code generation
- Internet speed test
- Location services
- Cryptocurrency prices
- Text translation
- Password generator
- Battery alerts
- System information
- And much more!

## 📝 License
MIT License - Feel free to modify and distribute

## 🙏 Credits
Built with Python and various open-source libraries

## ⭐ Show Your Support
If you find Jarvis helpful, give it a star!
