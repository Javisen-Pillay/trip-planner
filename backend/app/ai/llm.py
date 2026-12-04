from langchain_groq import ChatGroq

from app.core.config import settings


def get_llm() -> ChatGroq:
    if not settings.GROQ_API_KEY:
        raise RuntimeError("GROQ_API_KEY is missing")

    return ChatGroq(
        model=settings.GROQ_MODEL,
        api_key=settings.GROQ_API_KEY,
        temperature=0.2,
        max_tokens=4096,
        timeout=60,
        max_retries=1,
    )
