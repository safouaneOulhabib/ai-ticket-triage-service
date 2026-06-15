from app.llm_service import ask_groq


def generate_answer(question: str) -> str:
    return ask_groq(question)
