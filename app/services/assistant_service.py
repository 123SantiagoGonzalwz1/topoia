from pathlib import Path

from app.services.speech_service import SpeechService
from app.services.llm_service import LLMService

class AssistantService:
    def __init__(self, speech_service: SpeechService, llm_service: LLMService) -> None:
        self._speech_service = speech_service
        self._llm_service = llm_service

    def run(self) -> None:
        text = self._speech_service.listen(
            Path("temp/input.wav")
        )

        answer = self._llm_service.ask(text)

        self._speech_service.speak(answer)