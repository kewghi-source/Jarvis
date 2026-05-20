import time
import threading
import speech_recognition as sr

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.clock import Clock

from brain import brain
from voice import speak


# 🎤 MICROPHONE
r = sr.Recognizer()

def listen():
    try:
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source, duration=0.3)
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

        return r.recognize_google(audio, language="tr-TR").lower()

    except:
        return ""


# 🔵 UI
class UI(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)

        self.label = Label(text="JARVIS V11 MODULAR", font_size=24)
        self.add_widget(self.label)

        self.active = True
        threading.Thread(target=self.loop, daemon=True).start()

    def loop(self):
        while self.active:

            cmd = listen()

            if not cmd:
                continue

            if "jarvis" in cmd:

                cmd = cmd.replace("jarvis", "").strip()

                if cmd == "":
                    cmd = listen()

                response = brain(cmd)

                self.update_ui(response)
                speak(response)

            time.sleep(0.1)

    def update_ui(self, text):
        Clock.schedule_once(lambda dt: setattr(self.label, "text", text))


class JarvisApp(App):
    def build(self):
        return UI()


JarvisApp().run()