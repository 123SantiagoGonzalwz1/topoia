from app.modules.voice.interfaces.recorder import record_audio
from app.modules.voice.interfaces.transcriber import transcribe
from app.modules.ai.interfaces.assistant import ask
from app.modules.voice.interfaces.speaker import speak

record_audio()

question = transcribe("input.wav")

print(f"Usuario: {question}")

answer = ask(question)

print(f"Jarvis: {answer}")

speak(answer)