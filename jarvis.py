import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import smtplib
import pyjokes
import random
import sys

# -------------------- Configuration --------------------
MUSIC_DIR = 'D:\\Non Critical\\songs\\Favorite Songs2'
VS_CODE_PATH = "C:\\Users\\Tanishq Yadav\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
CHROME_PATH = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
EMAIL_USER = "tanishq.yadav477@gmail.com"
EMAIL_PASS = "your-password"
# Contacts dictionary for email
CONTACTS = {
    "tanishq": "tanishq.yadav477@gmail.com",
    "harry": "harry@example.com"
}
# -------------------------------------------------------

# Initialize TTS engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # 0 = male, 1 = female

# -------------------- Helper Functions --------------------
def speak(audio: str):
    """Speak the given text."""
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    """Greet the user based on the time of day."""
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning! I am Jarvis Sir. How may I help you?")
    elif 12 <= hour < 18:
        speak("Good Afternoon! I am Jarvis Sir. How may I help you?")
    else:
        speak("Good Evening! I am Jarvis Sir. How may I help you?")

def takeCommand() -> str:
    """Listen from microphone and return command as string."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
        return query.lower()
    except Exception:
        print("Say that again please...")
        return "none"

def sendEmail(to: str, content: str):
    """Send an email via Gmail."""
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)
        server.sendmail(EMAIL_USER, to, content)
        server.close()
        speak("Email has been sent successfully!")
    except Exception as e:
        print(e)
        speak("Sorry, I am not able to send the email.")

# -------------------- Main Jarvis Logic --------------------
def jarvis():
    wishMe()
    while True:
        query = takeCommand()
        if query == "none":
            continue

        # --------- Wikipedia + Google fallback ---------
        if 'wikipedia' in query:
            speak("Searching Wikipedia...")
            query_clean = query.replace("wikipedia", "").strip()
            try:
                results = wikipedia.summary(query_clean, sentences=3)
                speak("According to Wikipedia")
                print(results.encode("utf-8", "ignore").decode())
                speak(results)
            except wikipedia.exceptions.DisambiguationError:
                speak("Multiple results found. Opening Wikipedia page.")
                webbrowser.open(f"https://en.wikipedia.org/wiki/{query_clean.replace(' ', '_')}")
            except wikipedia.exceptions.PageError:
                speak("Page not found. Searching on Google instead.")
                webbrowser.open(f"https://www.google.com/search?q={query_clean}")
            except Exception as e:
                print(e)
                speak("Something went wrong. Searching on Google instead.")
                webbrowser.open(f"https://www.google.com/search?q={query_clean}")

        # --------- Open websites / searches ---------
        elif 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")
        elif 'search youtube' in query:
            search = query.replace("search youtube", "").strip()
            speak(f"Searching YouTube for {search}")
            webbrowser.open(f"https://www.youtube.com/results?search_query={search}")
        elif 'open google' in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")
        elif 'search google' in query:
            search = query.replace("search google", "").strip()
            speak(f"Searching Google for {search}")
            webbrowser.open(f"https://www.google.com/search?q={search}")
        elif 'open stackoverflow' in query:
            speak("Opening Stack Overflow")
            webbrowser.open("https://stackoverflow.com")

        # --------- Play music ---------
        elif 'play music' in query:
            try:
                songs = os.listdir(MUSIC_DIR)
                if songs:
                    song = random.choice(songs)
                    speak(f"Playing {song}")
                    os.startfile(os.path.join(MUSIC_DIR, song))
                else:
                    speak("No songs found in your music directory.")
            except Exception as e:
                print(e)
                speak("Sorry, I cannot play music right now.")

        # --------- Time & Date ---------
        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")
        elif 'the date' in query:
            strDate = datetime.datetime.now().strftime("%d-%m-%Y")
            speak(f"Sir, today's date is {strDate}")

        # --------- Open apps ---------
        elif 'open code' in query:
            try:
                speak("Opening Visual Studio Code")
                os.startfile(VS_CODE_PATH)
            except Exception as e:
                print(e)
                speak("Sorry, I cannot open VS Code.")
        elif 'open chrome' in query:
            try:
                speak("Opening Google Chrome")
                os.startfile(CHROME_PATH)
            except Exception as e:
                print(e)
                speak("Sorry, I cannot open Chrome.")

        # --------- Send email ---------
        elif 'email' in query:
            try:
                speak("Who should I send the email to?")
                recipient = takeCommand()
                if recipient == "none":
                    speak("Email cancelled.")
                    continue

                to = CONTACTS.get(recipient.lower())
                if not to:
                    speak(f"I don't have an email address for {recipient}.")
                    continue

                speak("What should I say?")
                content = takeCommand()
                if content == "none":
                    speak("Email cancelled.")
                    continue

                sendEmail(to, content)

            except Exception as e:
                print(e)
                speak("Sorry, I am not able to send the email.")

        # --------- Jokes ---------
        elif 'joke' in query:
            joke = pyjokes.get_joke()
            print(joke)
            speak(joke)

        # --------- Weather / Info ---------
        elif 'weather' in query:
            speak("Opening weather information for you")
            webbrowser.open("https://www.google.com/search?q=weather")

        # --------- Shutdown / Restart / Logoff ---------
        elif 'shutdown' in query:
            speak("Shutting down the system")
            os.system("shutdown /s /t 5")
        elif 'restart' in query:
            speak("Restarting the system")
            os.system("shutdown /r /t 5")
        elif 'log off' in query or 'sign out' in query:
            speak("Logging off the system")
            os.system("shutdown /l")

        # --------- Exit Jarvis ---------
        elif query in ['exit', 'quit', 'goodbye', 'stop']:
            speak("Goodbye Sir! Have a nice day.")
            sys.exit()

        # --------- Fallback to Google ---------
        else:
            speak(f"Searching Google for {query}")
            webbrowser.open(f"https://www.google.com/search?q={query}")


# -------------------- Start Jarvis --------------------
if __name__ == "__main__":
    jarvis()
