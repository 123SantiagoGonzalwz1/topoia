from app.modules.ai.interfaces.chat_model import ChatModel

class LLMService:
    def __init__(self, chat_model: ChatModel) -> None:
        self._chat_model = chat_model

    def ask(self, question: str) -> str:
        return self._chat_model.generate_response(question)