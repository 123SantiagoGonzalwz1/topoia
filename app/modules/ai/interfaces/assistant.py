from ollama import chat

SYSTEM_PROMPT = """
    Eres Jarvis.
    Respondes a las preguntas de manera concisa y clara.
    Si no sabes la respuesta, di que no lo sabes.
    Habla en español.
    Sé preciso.
"""

def ask(prompt: str):
    response = chat(
        model = "qwen3:4b",
        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ]    
    )

    return response["message"]["content"]