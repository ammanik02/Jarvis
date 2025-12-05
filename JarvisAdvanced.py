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
import json
import subprocess
import wikipedia
from gtts import gTTS
from playsound import playsound
import pyautogui
import time
import platform
import getpass
import qrcode
from PIL import Image
import speedtest
import geocoder
import pyjokes

# Configuration
API_KEY = "your_openweathermap_api_key_here"
NEWS_API_KEY = "your_newsapi_key_here"  # Get from https://newsapi.org
EXCHANGE_API_KEY = "your_exchangerate_api_key_here"  # Get from https://exchangerate-api.com

# Initialize TTS engine
engine = pyttsx3.init()
engine.setProperty('rate', 180)
voices = engine.getProperty('voices')
english_voice_id = next((v.id for v in voices if 'english' in v.name.lower()), None)

# Global variables
current_language = "en-in"
command_log_file = "command_log.json"
notes_file = "jarvis_notes.json"
reminders_file = "jarvis_reminders.json"

def speak(text):
    """Text to speech function"""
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

def take_command():
    """Listen to user voice command"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        recognizer.energy_threshold = 300
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
    try:
        query = recognizer.recognize_google(audio, language=current_language)
        print(f"User: {query}")
        return query.lower()
    except sr.WaitTimeoutError:
        return ""
    except Exception as e:
        print(f"Recognition error: {e}")
        return ""

def log_command(command):
    """Log commands to file"""
    log = {"command": command, "time": str(datetime.datetime.now())}
    try:
        with open(command_log_file, "a") as f:
            f.write(json.dumps(log) + "\n")
    except:
        pass

def is_connected():
    """Check internet connectivity"""
    try:
        socket.create_connection(("1.1.1.1", 53), timeout=3)
        return True
    except:
        return False

def get_weather(city="Delhi"):
    """Get weather information"""
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url, timeout=5).json()
        if response.get("cod") == 200:
            temp = response["main"]["temp"]
            feels_like = response["main"]["feels_like"]
            desc = response["weather"][0]["description"]
            humidity = response["main"]["humidity"]
            msg = f"Temperature in {city} is {temp}°C, feels like {feels_like}°C. Weather is {desc} with {humidity}% humidity."
            speak(msg)
        else:
            speak("Unable to fetch weather data.")
    except:
        speak("Weather service unavailable.")

def get_news():
    """Fetch latest news headlines"""
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"
    try:
        response = requests.get(url, timeout=5).json()
        if response.get("status") == "ok":
            articles = response["articles"][:5]
            speak("Here are the top 5 news headlines")
            for i, article in enumerate(articles, 1):
                print(f"{i}. {article['title']}")
                speak(f"Headline {i}. {article['title']}")
        else:
            speak("Unable to fetch news.")
    except:
        speak("News service unavailable.")

def system_health():
    """Get system health information"""
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    battery = psutil.sensors_battery()
    
    msg = f"CPU usage is {cpu}%, Memory usage is {memory}%, Disk usage is {disk}%"
    if battery:
        msg += f", Battery is at {battery.percent}%"
        if battery.power_plugged:
            msg += " and charging"
    speak(msg)

def calculate(expression):
    """Perform calculations"""
    try:
        # Clean the expression
        expression = expression.replace("x", "*").replace("plus", "+").replace("minus", "-")
        expression = expression.replace("multiply", "*").replace("divide", "/")
        result = eval(expression)
        speak(f"The result is {result}")
        return result
    except:
        speak("Sorry, I couldn't calculate that.")
        return None

def save_note(note_text):
    """Save a note"""
    try:
        notes = []
        if os.path.exists(notes_file):
            with open(notes_file, "r") as f:
                notes = json.load(f)
        
        notes.append({
            "note": note_text,
            "time": str(datetime.datetime.now())
        })
        
        with open(notes_file, "w") as f:
            json.dump(notes, f, indent=2)
        
        speak("Note saved successfully.")
    except:
        speak("Failed to save note.")

def read_notes():
    """Read all saved notes"""
    try:
        if os.path.exists(notes_file):
            with open(notes_file, "r") as f:
                notes = json.load(f)
            
            if notes:
                speak(f"You have {len(notes)} notes.")
                for i, note in enumerate(notes, 1):
                    print(f"{i}. {note['note']} - {note['time']}")
                    speak(f"Note {i}. {note['note']}")
            else:
                speak("You have no saved notes.")
        else:
            speak("You have no saved notes.")
    except:
        speak("Failed to read notes.")

def tell_joke():
    """Tell a random joke"""
    try:
        joke = pyjokes.get_joke()
        speak(joke)
    except:
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "Why don't programmers like nature? It has too many bugs!",
            "What do you call a bear with no teeth? A gummy bear!",
            "Why did the coffee file a police report? It got mugged!"
        ]
        speak(random.choice(jokes))

def wikipedia_search(query):
    """Search Wikipedia"""
    try:
        speak(f"Searching Wikipedia for {query}")
        result = wikipedia.summary(query, sentences=2)
        speak("According to Wikipedia")
        speak(result)
        print(result)
    except:
        speak("Sorry, I couldn't find that on Wikipedia.")

def take_screenshot():
    """Take a screenshot"""
    try:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"
        screenshot = pyautogui.screenshot()
        screenshot.save(filename)
        speak(f"Screenshot saved as {filename}")
    except:
        speak("Failed to take screenshot.")

def set_reminder(reminder_text, minutes):
    """Set a reminder"""
    try:
        reminders = []
        if os.path.exists(reminders_file):
            with open(reminders_file, "r") as f:
                reminders = json.load(f)
        
        reminder_time = datetime.datetime.now() + datetime.timedelta(minutes=minutes)
        reminders.append({
            "reminder": reminder_text,
            "time": str(reminder_time)
        })
        
        with open(reminders_file, "w") as f:
            json.dump(reminders, f, indent=2)
        
        speak(f"Reminder set for {minutes} minutes from now.")
    except:
        speak("Failed to set reminder.")

def open_application(app_name):
    """Open applications"""
    apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "paint": "mspaint.exe",
        "chrome": "chrome.exe",
        "edge": "msedge.exe",
        "explorer": "explorer.exe",
        "cmd": "cmd.exe",
        "powershell": "powershell.exe",
        "task manager": "taskmgr.exe",
        "control panel": "control.exe"
    }
    
    if app_name in apps:
        try:
            subprocess.Popen(apps[app_name])
            speak(f"Opening {app_name}")
        except:
            speak(f"Failed to open {app_name}")
    else:
        speak(f"I don't know how to open {app_name}")

def get_location():
    """Get current location"""
    try:
        g = geocoder.ip('me')
        if g.ok:
            speak(f"You are currently in {g.city}, {g.state}, {g.country}")
            return g
        else:
            speak("Unable to determine location.")
            return None
    except:
        speak("Location service unavailable.")
        return None

def internet_speed_test():
    """Test internet speed"""
    try:
        speak("Testing internet speed. This may take a moment.")
        st = speedtest.Speedtest()
        st.get_best_server()
        
        download_speed = st.download() / 1_000_000  # Convert to Mbps
        upload_speed = st.upload() / 1_000_000  # Convert to Mbps
        ping = st.results.ping
        
        speak(f"Download speed is {download_speed:.2f} megabits per second")
        speak(f"Upload speed is {upload_speed:.2f} megabits per second")
        speak(f"Ping is {ping:.2f} milliseconds")
    except:
        speak("Speed test failed. Please check your internet connection.")

def generate_qr_code(data, filename="qrcode.png"):
    """Generate QR code"""
    try:
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(filename)
        speak(f"QR code generated and saved as {filename}")
        img.show()
    except:
        speak("Failed to generate QR code.")

def get_system_info():
    """Get detailed system information"""
    try:
        info = f"System: {platform.system()} {platform.release()}"
        info += f", Processor: {platform.processor()}"
        info += f", Machine: {platform.machine()}"
        info += f", User: {getpass.getuser()}"
        
        speak(info)
        print(info)
    except:
        speak("Failed to get system information.")

def currency_converter(amount, from_currency, to_currency):
    """Convert currency"""
    try:
        url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
        response = requests.get(url, timeout=5).json()
        
        if "rates" in response:
            rate = response["rates"].get(to_currency)
            if rate:
                converted = amount * rate
                speak(f"{amount} {from_currency} equals {converted:.2f} {to_currency}")
                return converted
            else:
                speak(f"Currency {to_currency} not found.")
        else:
            speak("Currency conversion failed.")
    except:
        speak("Currency service unavailable.")
    return None

def translate_text(text, target_lang="hi"):
    """Translate text using Google Translate API"""
    try:
        from googletrans import Translator
        translator = Translator()
        result = translator.translate(text, dest=target_lang)
        speak(f"Translation: {result.text}")
        print(f"Translation: {result.text}")
        return result.text
    except:
        speak("Translation service unavailable.")
        return None

def get_ip_address():
    """Get IP address"""
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        
        # Get public IP
        public_ip = requests.get('https://api.ipify.org', timeout=5).text
        
        speak(f"Your local IP is {local_ip}")
        speak(f"Your public IP is {public_ip}")
        print(f"Local IP: {local_ip}")
        print(f"Public IP: {public_ip}")
    except:
        speak("Failed to get IP address.")

def set_alarm(alarm_time):
    """Set an alarm"""
    try:
        alarm_hour, alarm_minute = map(int, alarm_time.split(":"))
        speak(f"Alarm set for {alarm_hour}:{alarm_minute:02d}")
        
        while True:
            now = datetime.datetime.now()
            if now.hour == alarm_hour and now.minute == alarm_minute:
                speak("Wake up! Your alarm is ringing!")
                for _ in range(5):
                    print("\a")  # Beep sound
                    time.sleep(1)
                break
            time.sleep(30)
    except:
        speak("Failed to set alarm. Please use format HH:MM")

def read_pdf(file_path):
    """Read PDF file"""
    try:
        import PyPDF2
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            num_pages = len(pdf_reader.pages)
            speak(f"This PDF has {num_pages} pages. Reading first page.")
            
            page = pdf_reader.pages[0]
            text = page.extract_text()
            speak(text[:500])  # Read first 500 characters
            print(text)
    except:
        speak("Failed to read PDF file.")

def send_email_notification(subject, body):
    """Send email notification (requires setup)"""
    speak("Email feature requires SMTP configuration. Please set up your email credentials in the code.")
    # This is a placeholder - users need to configure their SMTP settings

def get_crypto_price(crypto="bitcoin"):
    """Get cryptocurrency price"""
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={crypto}&vs_currencies=usd,inr"
        response = requests.get(url, timeout=5).json()
        
        if crypto in response:
            usd_price = response[crypto]["usd"]
            inr_price = response[crypto]["inr"]
            speak(f"{crypto} price is {usd_price} US dollars or {inr_price} Indian rupees")
        else:
            speak(f"Unable to fetch {crypto} price.")
    except:
        speak("Cryptocurrency service unavailable.")

def get_random_fact():
    """Get random interesting fact"""
    try:
        response = requests.get("https://uselessfacts.jsph.pl/random.json?language=en", timeout=5).json()
        fact = response["text"]
        speak(f"Here's an interesting fact: {fact}")
        print(fact)
    except:
        facts = [
            "Honey never spoils. Archaeologists have found 3000-year-old honey in Egyptian tombs that's still edible.",
            "A day on Venus is longer than its year.",
            "Octopuses have three hearts.",
            "Bananas are berries, but strawberries aren't.",
            "The shortest war in history lasted 38 minutes."
        ]
        fact = random.choice(facts)
        speak(f"Here's an interesting fact: {fact}")

def get_quote():
    """Get inspirational quote"""
    try:
        response = requests.get("https://api.quotable.io/random", timeout=5).json()
        quote = response["content"]
        author = response["author"]
        speak(f"{quote} by {author}")
        print(f'"{quote}" - {author}')
    except:
        quotes = [
            "The only way to do great work is to love what you do. - Steve Jobs",
            "Innovation distinguishes between a leader and a follower. - Steve Jobs",
            "Stay hungry, stay foolish. - Steve Jobs"
        ]
        quote = random.choice(quotes)
        speak(quote)

def flip_coin():
    """Flip a coin"""
    result = random.choice(["Heads", "Tails"])
    speak(f"The coin landed on {result}")

def roll_dice(sides=6):
    """Roll a dice"""
    result = random.randint(1, sides)
    speak(f"You rolled a {result}")

def password_generator(length=12):
    """Generate random password"""
    import string
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    speak(f"Generated password: {password}")
    print(f"Password: {password}")
    return password

def battery_alert():
    """Check battery and alert if low"""
    battery = psutil.sensors_battery()
    if battery:
        if battery.percent < 20 and not battery.power_plugged:
            speak(f"Warning! Battery is at {battery.percent}%. Please charge your device.")
        elif battery.percent == 100 and battery.power_plugged:
            speak("Battery is fully charged. You can unplug the charger.")

def empty_recycle_bin():
    """Empty recycle bin"""
    try:
        import winshell
        winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=False)
        speak("Recycle bin emptied successfully.")
    except:
        speak("Failed to empty recycle bin.")

def lock_screen():
    """Lock the computer"""
    speak("Locking the screen.")
    os.system("rundll32.exe user32.dll,LockWorkStation")

def create_folder(folder_name):
    """Create a new folder"""
    try:
        os.makedirs(folder_name, exist_ok=True)
        speak(f"Folder {folder_name} created successfully.")
    except:
        speak(f"Failed to create folder {folder_name}.")

def execute_command(command):
    """Execute user commands"""
    global current_language
    
    if not command:
        return
    
    log_command(command)
    command = command.lower()

    # Language switching
    if "hindi" in command or "हिंदी" in command:
        current_language = "hi-in"
        speak("अब मैं हिंदी में बात करूंगा।")
    
    elif "english" in command or "अंग्रेजी" in command:
        current_language = "en-in"
        speak("Switched to English.")
    
    # Exit commands
    elif any(kw in command for kw in ["exit", "stop", "quit", "goodbye", "बंद"]):
        speak("Goodbye! Have a great day!")
        exit()
    
    # Time and date
    elif "time" in command or "समय" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {now}")
    
    elif "date" in command or "तारीख" in command:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        speak(f"Today is {today}")
    
    # Weather
    elif "weather" in command or "मौसम" in command:
        if "in" in command:
            city = command.split("in")[-1].strip()
            get_weather(city)
        else:
            get_weather()
    
    # News
    elif "news" in command or "headlines" in command:
        get_news()
    
    # System information
    elif "system" in command or "health" in command or "status" in command:
        system_health()
    
    # Internet check
    elif "internet" in command or "connection" in command:
        if is_connected():
            speak("Internet is working fine.")
        else:
            speak("No internet connection.")
    
    # Open websites
    elif "open" in command or "खोलो" in command:
        if "youtube" in command:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")
        elif "google" in command:
            webbrowser.open("https://google.com")
            speak("Opening Google")
        elif "gmail" in command:
            webbrowser.open("https://gmail.com")
            speak("Opening Gmail")
        elif "github" in command:
            webbrowser.open("https://github.com")
            speak("Opening GitHub")
        else:
            speak("Please specify which website to open.")
    
    # Play music
    elif "music" in command or "song" in command or "गाना" in command:
        music_path = "C:\\Music"
        if os.path.exists(music_path):
            songs = [s for s in os.listdir(music_path) if s.endswith(('.mp3', '.wav', '.flac'))]
            if songs:
                song = random.choice(songs)
                os.startfile(os.path.join(music_path, song))
                speak(f"Playing {song}")
            else:
                speak("No music files found.")
        else:
            speak("Music folder not found.")
    
    # Search
    elif "search" in command or "सर्च" in command:
        query = command.replace("search", "").replace("for", "").replace("सर्च", "").strip()
        if query:
            pywhatkit.search(query)
            speak(f"Searching for {query}")
        else:
            speak("What should I search for?")
    
    # Wikipedia
    elif "wikipedia" in command or "wiki" in command:
        query = command.replace("wikipedia", "").replace("wiki", "").replace("search", "").strip()
        if query:
            wikipedia_search(query)
        else:
            speak("What should I search on Wikipedia?")
    
    # Calculations
    elif "calculate" in command or "compute" in command:
        expression = command.replace("calculate", "").replace("compute", "").strip()
        calculate(expression)
    
    # Notes
    elif "note" in command or "write" in command:
        if "read" in command or "show" in command:
            read_notes()
        else:
            speak("What should I note down?")
            note_text = take_command()
            if note_text:
                save_note(note_text)
    
    # Jokes
    elif "joke" in command or "funny" in command:
        tell_joke()
    
    # Screenshot
    elif "screenshot" in command or "capture" in command:
        take_screenshot()
    
    # Open applications
    elif "open" in command and any(app in command for app in ["notepad", "calculator", "paint", "chrome", "edge"]):
        for app in ["notepad", "calculator", "paint", "chrome", "edge"]:
            if app in command:
                open_application(app)
                break
    
    # Volume control
    elif "volume" in command:
        if "up" in command or "increase" in command:
            for _ in range(5):
                pyautogui.press("volumeup")
            speak("Volume increased")
        elif "down" in command or "decrease" in command:
            for _ in range(5):
                pyautogui.press("volumedown")
            speak("Volume decreased")
        elif "mute" in command:
            pyautogui.press("volumemute")
            speak("Volume muted")
    
    # Shutdown/Restart
    elif "shutdown" in command:
        speak("Shutting down the system in 30 seconds. Say cancel to abort.")
        os.system("shutdown /s /t 30")
    
    elif "restart" in command:
        speak("Restarting the system in 30 seconds. Say cancel to abort.")
        os.system("shutdown /r /t 30")
    
    elif "cancel" in command:
        os.system("shutdown /a")
        speak("Shutdown cancelled.")
    
    # Location
    elif "location" in command or "where am i" in command:
        get_location()
    
    # Speed test
    elif "speed test" in command or "internet speed" in command:
        internet_speed_test()
    
    # QR Code
    elif "qr code" in command or "generate qr" in command:
        speak("What data should I encode in the QR code?")
        data = take_command()
        if data:
            generate_qr_code(data)
    
    # System info
    elif "system info" in command or "system information" in command:
        get_system_info()
    
    # Currency conversion
    elif "convert currency" in command or "currency" in command:
        speak("Please say the amount, from currency, and to currency. For example: convert 100 USD to INR")
        # Simple parsing - can be enhanced
        try:
            parts = command.split()
            amount = float(parts[1])
            from_curr = parts[2].upper()
            to_curr = parts[4].upper()
            currency_converter(amount, from_curr, to_curr)
        except:
            speak("Please use format: convert [amount] [from] to [to]. Example: convert 100 USD to INR")
    
    # IP Address
    elif "ip address" in command or "my ip" in command:
        get_ip_address()
    
    # Cryptocurrency
    elif "crypto" in command or "bitcoin" in command or "ethereum" in command:
        if "bitcoin" in command:
            get_crypto_price("bitcoin")
        elif "ethereum" in command:
            get_crypto_price("ethereum")
        else:
            speak("Which cryptocurrency price do you want to know?")
    
    # Random fact
    elif "fact" in command or "tell me something" in command:
        get_random_fact()
    
    # Quote
    elif "quote" in command or "inspire me" in command or "motivation" in command:
        get_quote()
    
    # Coin flip
    elif "flip coin" in command or "toss coin" in command:
        flip_coin()
    
    # Roll dice
    elif "roll dice" in command or "dice" in command:
        roll_dice()
    
    # Password generator
    elif "password" in command and "generate" in command:
        speak("How many characters should the password be?")
        length_cmd = take_command()
        try:
            length = int(''.join(filter(str.isdigit, length_cmd)))
            password_generator(length)
        except:
            password_generator(12)
    
    # Battery alert
    elif "battery" in command and ("check" in command or "status" in command):
        battery_alert()
    
    # Empty recycle bin
    elif "empty" in command and "recycle" in command:
        speak("Are you sure you want to empty the recycle bin?")
        confirm = take_command()
        if "yes" in confirm or "sure" in confirm:
            empty_recycle_bin()
        else:
            speak("Operation cancelled.")
    
    # Lock screen
    elif "lock" in command and ("screen" in command or "computer" in command):
        lock_screen()
    
    # Create folder
    elif "create folder" in command or "make folder" in command:
        speak("What should I name the folder?")
        folder_name = take_command()
        if folder_name:
            create_folder(folder_name)
    
    # Translate
    elif "translate" in command:
        speak("What should I translate?")
        text = take_command()
        if text:
            if "hindi" in command:
                translate_text(text, "hi")
            elif "spanish" in command:
                translate_text(text, "es")
            elif "french" in command:
                translate_text(text, "fr")
            else:
                translate_text(text, "hi")
    
    # Read PDF
    elif "read pdf" in command:
        speak("Please provide the PDF file path.")
        # This would need file path input
        speak("PDF reading requires file path. Feature available for manual use.")
    
    # Set alarm
    elif "alarm" in command and "set" in command:
        speak("What time should I set the alarm? Please say in 24-hour format, like 14:30")
        alarm_time = take_command()
        if alarm_time:
            # Extract time from command
            import re
            time_match = re.search(r'(\d{1,2}):(\d{2})', alarm_time)
            if time_match:
                set_alarm(time_match.group(0))
            else:
                speak("Invalid time format. Please use HH:MM format.")
    
    # Help
    elif "help" in command or "commands" in command:
        speak("I can help you with: time, date, weather, news, system status, location, speed test, QR codes, currency conversion, IP address, cryptocurrency prices, facts, quotes, coin flip, dice roll, password generation, battery check, lock screen, create folders, translations, and much more. Just ask me!")
    
    else:
        speak("I didn't understand that command. Say help to see what I can do.")

def listen_for_wake_word():
    """Listen for wake word 'Jarvis'"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Waiting for wake word 'Jarvis'...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=3)
            trigger = r.recognize_google(audio).lower()
            if "jarvis" in trigger or "जारविस" in trigger:
                speak("Yes, I'm listening.")
                return True
        except:
            pass
    return False

def main():
    """Main function"""
    try:
        speak("Jarvis is online. Say Jarvis to activate me.")
        print("\n" + "="*50)
        print("JARVIS VOICE ASSISTANT")
        print("="*50)
        print("Say 'Jarvis' to activate")
        print("Say 'help' to see available commands")
        print("Say 'exit' to quit")
        print("Press Ctrl+C to stop")
        print("="*50 + "\n")
        
        while True:
            try:
                if listen_for_wake_word():
                    command = take_command()
                    if command:
                        execute_command(command)
            except KeyboardInterrupt:
                print("\n\nShutting down...")
                speak("Goodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")
                continue
    except Exception as e:
        print(f"\nFATAL ERROR: {e}")
        print("\nPossible issues:")
        print("1. Microphone not connected or not working")
        print("2. Missing dependencies - run: pip install -r requirements.txt")
        print("3. Audio drivers not installed")
        print("\nPress any key to exit...")
        input()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\nStartup Error: {e}")
        print("\nTroubleshooting:")
        print("1. Check if microphone is connected")
        print("2. Install dependencies: pip install -r requirements.txt")
        print("3. Check Python version: python --version (need 3.7+)")
        print("\nPress any key to exit...")
        input()
