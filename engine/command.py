import pyttsx3
import sounddevice as sd
import numpy as np
import speech_recognition as sr
from scipy.io.wavfile import write
import eel

@eel.expose
def speak(text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate', 174)
    engine.say(text)
    engine.runAndWait()

def takecommand():
    fs = 44100
    duration = 5  # seconds
    
    print("Speak...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype=np.int16)
    sd.wait()

    write("temp.wav", fs, audio)

    r = sr.Recognizer()

    with sr.AudioFile("temp.wav") as source:
        data = r.record(source)

    try:
        print("Recognizing...")
        text = r.recognize_google(data, language="en-IN")
        print("You said:", text)
        return text.lower()
    except:
        return ""

"""text = takecommand()
speak(text)"""
