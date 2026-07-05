import pyttsx3

from app.modules.voice.interfaces.speaker import SpeakerInterface

class Pyttsx3Speaker(SpeakerInterface):
    def __init__(self):
        self.engine = pyttsx3.init()

    def speak(self, text: str) -> None: 
        self.engine.say(text)
        self.engine.runAndWait()