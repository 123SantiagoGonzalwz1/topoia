from pathlib import Path

from app.modules.voice.interfaces.recorder import RecorderInterface
from app.modules.voice.interfaces.speaker import SpeakerInterface

class AudioService:
    def __init__(self, recorder: RecorderInterface, speaker: SpeakerInterface) -> None:
        self._recorder = recorder
        self._speaker = speaker

    def record_audio(self, file_path: Path) -> Path:
        """
        Graba audio y devuelve la ruta del archivo de audio grabado.
        """
        self._recorder.record(file_path)
        
        return file_path

    def speak_audio(self, txt: str) -> None:
        """
        Convierte texto a voz.
        """
        self._speaker.speak(txt)