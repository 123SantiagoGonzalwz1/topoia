from abc import ABC, abstractmethod

class SpeakerInterface(ABC):
    @abstractmethod
    def speak(self, text: str) -> None:
        """ Convierte texto a voz."""
        raise NotImplementedError()