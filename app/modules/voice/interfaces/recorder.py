
from abc import ABC, abstractmethod
from pathlib import Path

class RecorderInterface(ABC):
    @abstractmethod
    def record_audio(self, output_path: Path) -> None:
        """ Graba audio."""
        raise NotImplementedError()
    