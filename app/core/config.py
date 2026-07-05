from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "TopoIA"

    DEBUG: bool = True

    OLLAMA_URL: str = "http://localhost:11434"

    OLLAMA_MODEL: str = "qwen3:4b"

    WHISPER_MODEL: str = "base"

    SAMPLE_RATE: int = 16000

    RECORD_DURATION: int = 5

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()