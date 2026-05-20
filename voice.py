import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 170)

voices = engine.getProperty('voices')
if voices:
    engine.setProperty('voice', voices[0].id)

def speak(text):
    try:
        engine.say(text)
        engine.runAndWait()
    except:
        print("voice error")