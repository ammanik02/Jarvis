import os
import random
import datetime
import psutil
import webbrowser
import pywhatkit
import speech_recognition as sr
import pyttsx3
import requests
import socket
from gtts import gTTS
from playsound import playsound

# Set your OpenWeatherMap API key here
API_KEY = "your_openweathermap_api_key_here"

# Initialize TTS engine
engine = pyttsx3.init()
engine.setProperty('rate', 180)
voices = engine.getProperty('voices')

# Detect English voice
english_voice_id = next((v.id for v in voices if 'english' in v.name.lower()), None)
current_language = "en-in"

def speak(text):
    global current_language
    try:
        if current_language == "hi-in":
            tts = gTTS(text=text, lang='hi')
            tts.save("speak_hi.mp3")
            playsound("speak_hi.mp3")
            os.remove("speak_hi.mp3")
        else:
            engine.setProperty('voice', english_voice_id)
            engine.say(text)
            engine.runAndWait()
    except Exception as e:
        print(f"Speech error: {e}")
        fallback = text if current_language == "en-in" else "कुछ समस्या हो गई।"
        engine.say(fallback)
        engine.runAndWait()

def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for command...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)
    try:
        query = recognizer.recognize_google(audio, language=current_language)
        print(f"User: {query}")
        return query.lower()
    except:
        speak("Sorry, I didn’t catch that." if current_language == "en-in" else "माफ़ कीजिए, मैं समझ नहीं पाया।")
        return ""

def is_connected():
    try:
        socket.create_connection(("1.1.1.1", 53))
        return True
    except:
        return False

def get_weather(city="Delhi"):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=hi"
    try:
        response = requests.get(url).json()
        if response["cod"] == 200:
            temp = response["main"]["temp"]
            desc = response["weather"][0]["description"]
            speak(f"The temperature in {city} is {temp}°C with {desc}" if current_language == "en-in" else f"{city} में तापमान {temp} डिग्री सेल्सियस है और मौसम {desc} है।")
        else:
            speak("Unable to fetch weather data." if current_language == "en-in" else "मौसम की जानकारी नहीं मिल पाई।")
    except:
        speak("Network error while checking weather." if current_language == "en-in" else "मौसम देखने में त्रुटि आई।")

def system_health():
    cpu = psutil.cpu_percent()
    battery = psutil.sensors_battery()
    speak(f"CPU usage is {cpu} percent. Battery is at {battery.percent} percent." if current_language == "en-in" else f"सीपीयू {cpu}% उपयोग में है। बैटरी {battery.percent}% है।")

def execute_command(command):
    global current_language
    command = command.lower()

    if "hindi" in command or "हिंदी" in command:
        current_language = "hi-in"
        speak("अब मैं हिंदी में बात करूंगा।")
    elif "english" in command or "अंग्रेज़ी" in command:
        current_language = "en-in"
        speak("Switched to English.")
    elif any(kw in command for kw in ["exit", "stop", "quit", "बंद"]):
        speak("Goodbye!" if current_language == "en-in" else "अलविदा!")
        exit()
    elif any(kw in command for kw in ["time", "kitna baj", "समय"]):
        now = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {now}" if current_language == "en-in" else f"समय है {now}")
    elif "call" in command or "कॉल" in command:
        name = command.replace("call", "").replace("कॉल", "").strip()
        speak(f"Calling {name}... Just kidding!" if current_language == "en-in" else f"{name} को कॉल कर रहा हूँ... मजाक कर रहा हूँ।")
    elif "weather" in command or "मौसम" in command:
        get_weather()
    elif "open" in command or "खोलो" in command:
        if "youtube" in command:
            webbrowser.open("https://youtube.com")
        elif "google" in command:
            webbrowser.open("https://google.com")
        else:
            speak("Website not found." if current_language == "en-in" else "वेबसाइट नहीं मिली।")
    elif "music" in command or "गाना" in command:
        path = "C:\\Music"
        if os.path.exists(path):
            songs = os.listdir(path)
            os.startfile(os.path.join(path, random.choice(songs)))
        else:
            speak("Music folder not found." if current_language == "en-in" else "गाने का फोल्डर नहीं मिला।")
    elif "system" in command or "सिस्टम" in command:
        system_health()
    elif "search" in command or "सर्च" in command:
        topic = command.replace("search", "").replace("सर्च", "").strip()
        pywhatkit.search(topic)
        speak(f"Searching for {topic}" if current_language == "en-in" else f"{topic} के लिए खोज रहा हूँ।")
    elif "internet" in command or "नेटवर्क" in command:
        status = is_connected()
        speak("Internet is working." if status else "No internet connection." if current_language == "en-in" else "इंटरनेट चालू है।" if status else "इंटरनेट नहीं है।")
    else:
        speak("I didn't understand that command." if current_language == "en-in" else "मैं वो आदेश समझ नहीं पाया।")

def listen_for_wake_word():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Waiting for wake word...")
        audio = r.listen(source)
    try:
        trigger = r.recognize_google(audio).lower()
        if "jarvis" in trigger or "जारविस" in trigger:
            speak("Yes, I’m listening." if current_language == "en-in" else "जी, मैं सुन रहा हूँ।")
            return True
    except:
        pass
    return False

if __name__ == "__main__":
    speak("Jarvis is online." if current_language == "en-in" else "जारविस चालू है।")
    while True:
        if listen_for_wake_word():
            command = take_command()
            if command:
                execute_command(command)