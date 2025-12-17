import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr

def record_audio(seconds=4, fs=44100):
    print("Recording...")
    audio = sd.rec(int(seconds * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()
    print("Recording complete!")
    wav.write("temp.wav", fs, audio)
    return "temp.wav"

def speech_to_text():
    recognizer = sr.Recognizer()
    
    audio_file = record_audio()

    with sr.AudioFile(audio_file) as source:
        audio = recognizer.record(source)

    try:
        print("Recognizing...")
        text = recognizer.recognize_google(audio)
        print("You said:", text)
    except:
        print("Could not understand audio")

speech_to_text()
