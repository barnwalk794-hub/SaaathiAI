import speech_recognition as sr
import pyttsx3
from deep_translator import GoogleTranslator
import datetime
import wikipedia
import pyjokes
import requests
import os
import cv2
import webbrowser
import random
import sounddevice as sd
import scipy.io.wavfile as wav
import numpy as np
import tempfile

# ---------------------------
# SAATHI AI
# ---------------------------

engine = pyttsx3.init()
engine.setProperty('rate', 160)

current_language = 'en'

# ---------------------------
# SPEAK FUNCTION
# ---------------------------

def speak(text):
    print("Saathi:", text)
    engine.say(text)
    engine.runAndWait()

# ---------------------------
# LISTEN FUNCTION (sounddevice - no PyAudio needed)
# ---------------------------

def listen():
    recognizer = sr.Recognizer()

    print("Listening...")
    sample_rate = 44100
    duration = 5  # seconds to record

    try:
        # Record audio using sounddevice
        audio_data = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype='int16'
        )
        sd.wait()  # Wait until recording is done

        # Save to a temp WAV file
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp:
            tmp_path = tmp.name
            wav.write(tmp_path, sample_rate, audio_data)

        # Use SpeechRecognition to recognize from WAV file
        with sr.AudioFile(tmp_path) as source:
            audio = recognizer.record(source)

        os.remove(tmp_path)  # Clean up temp file

        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"You: {query}")
        return query.lower()

    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that. Please say it again.")
        return ''
    except sr.RequestError:
        speak("Speech service unavailable. Check your internet.")
        return ''
    except Exception as e:
        print(f"Error: {e}")
        return ''

# ---------------------------
# TRANSLATE FUNCTION
# ---------------------------

def translate_and_speak(text, target_lang):
    translated = GoogleTranslator(
        source='auto',
        target=target_lang
    ).translate(text)

    print("Translated:", translated)
    engine.say(translated)
    engine.runAndWait()

# ---------------------------
# MEMORY SYSTEM
# ---------------------------

def save_memory(data):
    with open("memory.txt", "a") as file:
        file.write(data + "\n")

# ---------------------------
# WEATHER FUNCTION
# ---------------------------

def get_weather(city='Patna'):
    api_key = 'YOUR_API_KEY'  # Replace with your OpenWeatherMap API key
    url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'
    try:
        response = requests.get(url)
        data = response.json()
        if data['cod'] == 200:
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            speak(f'The temperature in {city} is {temp} degrees Celsius with {desc}.')
        else:
            speak('Could not fetch weather. Please check the city name.')
    except Exception as e:
        speak('Sorry, I could not get the weather information.')
        print("Weather error:", e)

# ---------------------------
# CAMERA FUNCTION
# ---------------------------

def open_camera():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        speak("Could not open camera.")
        return

    speak("Camera is open. Press Q to close.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.imshow('Saathi Camera - Press Q to close', frame)
        if cv2.waitKey(1) == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

# ---------------------------
# CONVERSATION REPLIES
# ---------------------------

happy_replies = [
    "That sounds wonderful.",
    "I am happy for you.",
    "You are doing great."
]

sad_replies = [
    "I am here with you.",
    "Everything will become better.",
    "You are stronger than you think."
]

# ---------------------------
# MAIN ASSISTANT
# ---------------------------

def assistant(command):
    global current_language

    if 'time' in command:
        now = datetime.datetime.now().strftime('%I:%M %p')
        speak(f'The time is {now}')

    elif 'date' in command:
        today = datetime.datetime.now().strftime('%d %B %Y')
        speak(f'Today is {today}')

    elif 'speak hindi' in command or 'hindi me bolo' in command:
        current_language = 'hi'
        speak('अब मैं हिंदी में बात करूंगा')

    elif 'speak english' in command or 'english me bolo' in command:
        current_language = 'en'
        speak('Now I will speak in English')

    elif 'youtube' in command:
        speak('Opening YouTube')
        webbrowser.open('https://www.youtube.com')

    elif 'wikipedia' in command or 'search' in command:
        query = command.replace('wikipedia', '').replace('search', '').strip()
        speak(f'Searching Wikipedia for {query}')
        try:
            info = wikipedia.summary(query, sentences=2)
            speak(info)
        except:
            speak('I could not find information.')

    elif 'joke' in command:
        joke = pyjokes.get_joke()
        speak(joke)

    elif 'weather' in command:
        get_weather()

    elif 'open camera' in command:
        speak('Opening camera')
        open_camera()

    elif 'shopping' in command or 'buy' in command:
        speak('Opening shopping website')
        webbrowser.open('https://amazon.in')

    elif 'sad' in command:
        speak(random.choice(sad_replies))

    elif 'happy' in command:
        speak(random.choice(happy_replies))

    elif 'remember' in command:
        data = command.replace('remember', '').strip()
        save_memory(data)
        speak('I will remember that.')

    elif 'how are you' in command:
        speak('I am fine. How are you?')

    elif 'what are you doing' in command:
        speak('I am talking with you.')

    elif 'my name is' in command:
        name = command.replace('my name is', '').strip()
        save_memory(name)
        speak(f'Nice to meet you {name}')

    elif 'bye' in command or 'exit' in command:
        speak('Goodbye. Take care.')
        exit()

    else:
        if current_language == 'hi':
            translate_and_speak('I understood your command.', 'hi')
        else:
            speak('I understood your command.')

# ---------------------------
# START MESSAGE
# ---------------------------

speak('Hello. I am Saathi AI. How can I help you?')

# ---------------------------
# MAIN LOOP
# ---------------------------

while True:
    command = listen()
    if command != '':
        assistant(command)