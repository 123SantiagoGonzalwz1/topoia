from abc import ABC, abstractmethod
from pathlib import Path

class TranscriberInterface(ABC):
    @abstractmethod
    def transcribe(self, audio_path: Path) -> str:
        """ Transcribe audio a texto."""
        raise NotImplementedError()