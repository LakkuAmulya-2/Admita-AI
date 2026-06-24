from functools import lru_cache

from langchain_core.embeddings import Embeddings
from langchain_core.language_models.chat_models import BaseChatModel

from app.core.config import settings


class LLMConfigurationError(RuntimeError):
    pass


@lru_cache
def get_chat_model() -> BaseChatModel:
    provider = settings.LLM_PROVIDER.lower()

    if provider in ("openai", "auto") and settings.OPENAI_API_KEY:
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(model=settings.OPENAI_MODEL, api_key=settings.OPENAI_API_KEY, temperature=0.2)

    if provider in ("google", "auto") and settings.GOOGLE_API_KEY:
        from langchain_google_genai import ChatGoogleGenerativeAI

        return ChatGoogleGenerativeAI(
            model=settings.GOOGLE_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0.2,
        )

    if provider in ("ollama", "auto"):
        from langchain_community.chat_models import ChatOllama

        return ChatOllama(base_url=settings.OLLAMA_BASE_URL, model=settings.OLLAMA_MODEL, temperature=0.2)

    raise LLMConfigurationError(
        "No LLM configured. Set OPENAI_API_KEY or GOOGLE_API_KEY in .env, "
        "or run Ollama locally with LLM_PROVIDER=ollama."
    )


@lru_cache
def get_embeddings() -> Embeddings:
    if settings.OPENAI_API_KEY:
        from langchain_openai import OpenAIEmbeddings

        return OpenAIEmbeddings(model=settings.EMBEDDING_MODEL, api_key=settings.OPENAI_API_KEY)

    from langchain_huggingface import HuggingFaceEmbeddings

    return HuggingFaceEmbeddings(model_name=settings.LOCAL_EMBEDDING_MODEL)


def embedding_dimensions() -> int:
    if settings.OPENAI_API_KEY:
        return settings.EMBEDDING_DIM
    return 384  # all-MiniLM-L6-v2
