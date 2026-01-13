import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

listener = sr.Recognizer()
speaker = pyttsx3.init()

def talk(text):
    speaker.say(text)
    speaker.runAndWait()

talk("Voice assistant started")

while True:
    try:
        with sr.Microphone() as source:
            print("Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice).lower()
            print("You said:", command)

            # HELLO
            if "hello" in command:
                talk("Hello! How can I help you?")

            # TIME
            elif "time" in command:
                time = datetime.datetime.now().strftime("%I:%M %p")
                talk("Current time is " + time)

            # DATE
            elif "date" in command:
                date = datetime.datetime.now().strftime("%d %B %Y")
                talk("Today's date is " + date)

            # GOOGLE SEARCH
            elif "search" in command:
                query = command.replace("search", "")
                talk("Searching on Google")
                webbrowser.open("https://www.google.com/search?q=" + query)

            # WEATHER
            elif "weather" in command:
                talk("Showing weather information")
                webbrowser.open("https://www.google.com/search?q=weather")

            # EXIT
            elif "exit" in command:
                talk("Goodbye")
                break

            else:
                talk("Sorry, I don't understand that")

    except:
        talk("Please repeat")
