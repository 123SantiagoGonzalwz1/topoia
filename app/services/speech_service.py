from pathlib import Path

from app.services.audio_service import AudioService
from app.modules.voice.interfaces.transcriber import TranscriberInterface

class SpeechService:
    def __init__(self, audio_service: AudioService, transcriber: TranscriberInterface) -> None:
        self._audio_service = audio_service
        self._transcriber = transcriber

    def listen(self, file_path: Path) -> str:
        """
        Graba audio y lo transcribe a texto.
        """
        self._audio_service.record_audio(file_path)
        return self._transcriber.transcribe(file_path)
    
    def speak(self, txt: str) -> None:
        """
        Convierte texto a voz.
        """
        self._audio_service.speak_audio(txt)
