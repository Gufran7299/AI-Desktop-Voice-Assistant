import pyttsx3  # pip install pyttsx3
import speech_recognition as sr  # pip install speechRecognition
import datetime
import wikipedia  # pip install wikipedia
import webbrowser
import os
import smtplib

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Female voice


def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def wishMe():
    hour = int(datetime.datetime.now().hour)

    if 0 <= hour < 12:
        speak("Good Morning Sir, Welcome to our project!")
    elif 12 <= hour < 18:
        speak("Good Afternoon Sir, Welcome to our project!")
    else:
        speak("Good Evening Sir, Welcome to our project!")

    speak("I am Jarvis. Please tell me how may I assist you.")


def takeCommand():
    # microphone input, string output
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception:
        print("Say that again please...")
        return "None"

    return query


def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()

    # IMPORTANT: Replace with APP PASSWORD, not real password!
    server.login('your_email@gmail.com', 'your_app_password')

    server.sendmail('your_email@gmail.com', to, content)
    server.close()


if __name__ == "__main__":
    wishMe()

    while True:
        query = takeCommand().lower()

        # ----------------- TASKS -----------------

        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=1)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        elif 'open youtube' in query:
            webbrowser.open("https://youtube.com")

        elif 'open google' in query:
            webbrowser.open("https://google.com")

        elif 'open stackoverflow' in query:
            webbrowser.open("https://stackoverflow.com")

        elif 'open bansal website' in query:
            webbrowser.open("https://www.bansaliet.in/")

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")

        elif 'open code' in query:
            codePath = "C:\\Users\\Haris\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)

        elif 'thank we' in query:
            print("Please sir, in friendship no thank you and no sorry.")
            speak("Please sir, in friendship no thank you and no sorry.")

        elif 'open best restaurants' in query:
            webbrowser.open(
                "https://www.tripadvisor.in/Restaurants-g297684-Lucknow_Lucknow_District_Uttar_Pradesh.html")

        elif 'open list of colleges' in query:
            webbrowser.open(
                "http://www.studyguideindia.com/Colleges/Citywisecolleges-india.asp")

        elif 'open result of last semester' in query:
            webbrowser.open(
                "http://cloudportal.sathyabama.ac.in/sist_semester_jan_2021/login.php")

        elif 'open amazon' in query:
            webbrowser.open("https://amazon.com")
ṇ
        elif 'open flipkart' in query:
            webbrowser.open("https://flipkart.com")

        elif 'open book my show' in query:
            webbrowser.open("https://in.bookmyshow.com/")

        