from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    APP_NAME: str = "TripPlanner"
    APP_VERSION: str = "0.1.0"
    ENVIRONMENT: str = "development"

    FRONTEND_URL: str = "http://localhost:5173"

    DATABASE_URL: str
    TEST_DATABASE_URL: str | None = None
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_API_KEY: str = ""
    QDRANT_COLLECTION: str = "travel_knowledge"
    EMBEDDING_MODEL: str = "BAAI/bge-small-en-v1.5"

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "openai/gpt-oss-20b"

    model_config = SettingsConfigDict(
        env_file=BACKEND_DIR / ".env",
        extra="ignore",
    )


settings = Settings()
