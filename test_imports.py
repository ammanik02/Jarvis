"""
Test script to check if all required libraries are installed
"""
import sys

print("="*50)
print("JARVIS DEPENDENCY CHECK")
print("="*50)
print()

required_modules = [
    ('pyttsx3', 'Text-to-Speech'),
    ('speech_recognition', 'Voice Recognition'),
    ('pywhatkit', 'Web Automation'),
    ('requests', 'HTTP Requests'),
    ('psutil', 'System Monitoring'),
    ('gtts', 'Google Text-to-Speech'),
    ('playsound', 'Audio Playback'),
    ('wikipedia', 'Wikipedia API'),
    ('pyautogui', 'GUI Automation'),
    ('qrcode', 'QR Code Generation'),
    ('PIL', 'Image Processing (Pillow)'),
    ('speedtest', 'Speed Test'),
    ('geocoder', 'Location Services'),
    ('pyjokes', 'Jokes Library'),
]

missing = []
installed = []

for module, description in required_modules:
    try:
        __import__(module)
        print(f"✓ {module:20} - {description}")
        installed.append(module)
    except ImportError:
        print(f"✗ {module:20} - {description} [MISSING]")
        missing.append(module)

print()
print("="*50)
print(f"Installed: {len(installed)}/{len(required_modules)}")
print(f"Missing: {len(missing)}/{len(required_modules)}")
print("="*50)

if missing:
    print()
    print("Missing modules:")
    for module in missing:
        print(f"  - {module}")
    print()
    print("To install missing modules, run:")
    print("  pip install -r requirements.txt")
    print()
    sys.exit(1)
else:
    print()
    print("✓ All dependencies are installed!")
    print("✓ Jarvis is ready to run!")
    print()
    
    # Test microphone
    print("Testing microphone access...")
    try:
        import speech_recognition as sr
        r = sr.Recognizer()
        mic_list = sr.Microphone.list_microphone_names()
        print(f"✓ Found {len(mic_list)} microphone(s)")
        if mic_list:
            print("  Available microphones:")
            for i, mic in enumerate(mic_list):
                print(f"    {i}: {mic}")
    except Exception as e:
        print(f"✗ Microphone test failed: {e}")
    
    print()
    print("="*50)
    print("Press Enter to exit...")
    input()
