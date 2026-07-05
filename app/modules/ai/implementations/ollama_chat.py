from ollama import Client

from app.core.config import settings
from app.modules.ai.interfaces.chat_model import ChatModel

class OllamaChat(ChatModel):
    def __init__(self):
        self.client = Client(base_url=settings.OLLAMA_URL)

    def generate(self, prompt: str) -> str:
        response = self.client.chat(
            model=settings.OLLAMA_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": """
                        Eres Jarvis.
                        Respondes a las preguntas de manera concisa y clara.
                        Si no sabes la respuesta, di que no lo sabes.
                        Habla en español.
                        Sé preciso.
                    """
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]