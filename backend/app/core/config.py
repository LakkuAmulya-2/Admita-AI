from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(
            Path(__file__).resolve().parents[2] / ".env",
            Path(__file__).resolve().parents[3] / ".env",
        ),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    PROJECT_NAME: str = "Admita AI"
    BACKEND_CORS_ORIGINS: list[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]

    # SQLite by default — zero-config local dev. Use Postgres in production.
    DATABASE_URL: str = "sqlite:///./admita.db"

    REDIS_URL: str = "redis://localhost:6379/0"
    JWT_SECRET: str = "change-me-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_API_KEY: str | None = None

    EMBEDDING_SERVICE_URL: str = "http://localhost:8010"
    EMBEDDING_DIM: int = 1536
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    LOCAL_EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

    # LLM — set at least one provider key
    LLM_PROVIDER: str = "auto"  # auto | openai | google | ollama
    OPENAI_API_KEY: str | None = None
    OPENAI_MODEL: str = "gpt-4o-mini"
    GOOGLE_API_KEY: str | None = None
    GOOGLE_MODEL: str = "gemini-2.0-flash"
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3.2"

    HUMAN_IN_THE_LOOP: bool = True
    MAX_REACT_ITERATIONS: int = 8
    MAX_REPLAN_ATTEMPTS: int = 2

    MCP_COLLEGE_URL: str = "http://localhost:8001"
    MCP_SCHOLARSHIP_URL: str = "http://localhost:8002"
    MCP_ADMISSION_URL: str = "http://localhost:8003"
    MCP_EMAIL_URL: str = "http://localhost:8004"
    MCP_NOTIFICATION_URL: str = "http://localhost:8005"

    WORKFLOW_CRON_ENABLED: bool = True
    WORKFLOW_CRON_HOUR: int = 8

    LANGFUSE_API_KEY: str | None = None


settings = Settings()
