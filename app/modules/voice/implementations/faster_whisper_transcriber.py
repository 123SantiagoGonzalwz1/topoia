from pathlib import Path

from faster_whisper import WhisperModel

from app.core.config import settings
from app.modules.voice.interfaces.transcriber import TranscriberInterface

class FasterWhisperTranscriber(TranscriberInterface):
    def __init__(self):
        self.model = WhisperModel(
            settings.WHISPER_MODEL,
            device="cpu",
            compute_type="int8"
        )

    def transcribe(self, audio_path: Path) -> str:
        segments, _ = self.model.transcribe(str(audio_path), language="es")

        return " ".join(segment.text.strip() for segment in segments)