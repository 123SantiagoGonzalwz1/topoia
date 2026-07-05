from abc import ABC, abstractmethod

class ChatModel(ABC):
    @abstractmethod
    def generate_response(self, prompt: str) -> str:
        """Genera una respuesta basada en el prompt dado."""
        raise NotImplementedError()