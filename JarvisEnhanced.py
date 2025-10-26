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
from pydub import AudioSegment
from pydub.playback import play
import tkinter as tk
from tkinter import scrolledtext
from threading import Thread
import json

# Set your OpenWeatherMap API key here
API_KEY = "your_openweathermap_api_key_here"

# TTS engine
engine = pyttsx3.init()
engine.setProperty('rate', 180)
voices = engine.getProperty('voices')
english_voice = next((v.id for v in voices if 'english' in v.name.lower()), None)

# Global variables
current_language = "en-in"
command_log_file = "command_log.json"

# Logging function
def log_command(command):
    log = {"command": command, "time": str(datetime.datetime.now())}
    with open(command_log_file, "a") as f:
        f.write(json.dumps(log) + "\n")

# Speak function
def speak(text):
    global current_language
    try:
        if current_language == "hi-in":
            tts = gTTS(text=text, lang='hi')
            tts.save("speak_hi.mp3")
            audio = AudioSegment.from_mp3("speak_hi.mp3")
            play(audio)
            os.remove("speak_hi.mp3")
        else:
            engine.setProperty('voice', english_voice)
            engine.say(text)
            engine.runAndWait()
    except Exception as e:
        print(f"Speech error: {e}")
        engine.say("An error occurred.")
        engine.runAndWait()

# Offline voice recognition using Sphinx fallback
def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)
    try:
        query = recognizer.recognize_google(audio, language=current_language)
        print(f"User said: {query}")
        return query.lower()
    except:
        try:
            query = recognizer.recognize_sphinx(audio)
            return query.lower()
        except:
            speak("Sorry, I didn't catch that." if current_language == "en-in" else "माफ कीजिए, मैं समझ नहीं पाया।")
            return ""

def is_connected():
    try:
        socket.create_connection(("1.1.1.1", 53))
        return True
    except:
        return False

def get_weather(city="Delhi"):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=hi"
        response = requests.get(url).json()
        if response["cod"] == 200:
            temp = response["main"]["temp"]
            desc = response["weather"][0]["description"]
            msg = f"The temperature in {city} is {temp}°C with {desc}" if current_language == "en-in" else f"{city} में तापमान {temp} डिग्री सेल्सियस है और मौसम {desc} है।"
            speak(msg)
        else:
            speak("Unable to fetch weather info." if current_language == "en-in" else "मौसम जानकारी नहीं मिल पाई।")
    except:
        speak("Weather service failed." if current_language == "en-in" else "मौसम सेवा विफल रही।")

def system_status():
    cpu = psutil.cpu_percent()
    battery = psutil.sensors_battery().percent
    speak(f"CPU usage is {cpu} percent. Battery is at {battery} percent." if current_language == "en-in" else f"सीपीयू {cpu}% उपयोग में है। बैटरी {battery}% है।")

def execute_command(command):
    global current_language
    log_command(command)
    command = command.lower()

    if "hindi" in command or "हिंदी" in command:
        current_language = "hi-in"
        speak("अब मैं हिंदी में बात करूंगा।")
    elif "english" in command or "अंग्रेजी" in command:
        current_language = "en-in"
        speak("Switched to English.")
    elif "time" in command or "समय" in command:
        time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {time}" if current_language == "en-in" else f"समय है {time}")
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
        system_status()
    elif "internet" in command or "नेटवर्क" in command:
        if is_connected():
            speak("Internet is working." if current_language == "en-in" else "इंटरनेट चालू है।")
        else:
            speak("No internet connection." if current_language == "en-in" else "इंटरनेट नहीं है।")
    elif "search" in command or "सर्च" in command:
        query = command.replace("search", "").replace("सर्च", "").strip()
        pywhatkit.search(query)
        speak(f"Searching for {query}" if current_language == "en-in" else f"{query} के लिए खोज रहा हूँ।")
    elif any(kw in command for kw in ["exit", "stop", "quit", "बंद"]):
        speak("Goodbye!" if current_language == "en-in" else "अलविदा!")
        exit()
    else:
        speak("I didn't understand that." if current_language == "en-in" else "मैं समझ नहीं पाया।")

# GUI setup
def run_gui():
    def send():
        user_input = entry.get()
        entry.delete(0, tk.END)
        chat_area.insert(tk.END, f"You: {user_input}\n")
        execute_command(user_input)

    window = tk.Tk()
    window.title("Jarvis AI")

    chat_area = scrolledtext.ScrolledText(window, wrap=tk.WORD, width=60, height=20, font=("Arial", 12))
    chat_area.pack(padx=10, pady=10)
    chat_area.insert(tk.END, "Jarvis is online.\n")

    entry = tk.Entry(window, font=("Arial", 14))
    entry.pack(padx=10, pady=(0, 10), fill=tk.X)
    entry.bind("<Return>", lambda event: send())

    send_button = tk.Button(window, text="Send", command=send, font=("Arial", 12))
    send_button.pack(pady=(0, 10))

    Thread(target=voice_loop).start()
    window.mainloop()

def voice_loop():
    while True:
        command = take_command()
        if command:
            execute_command(command)

if __name__ == "__main__":
    run_gui()
