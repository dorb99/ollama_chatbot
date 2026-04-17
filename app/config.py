from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from the env"""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    OLLAMA_MODEL: str = "tinyllama"
    OLLAMA_BASE_URL: str = "http://localhost:11434"

    MONGODB_URI: str = "mongodb://localhost:27017"
    REDIS_URL: str = "redis://localhost:6379/0"
    # =====================================================

    JWT_SECRET_KEY: str = "something-Really-Secret-Key"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60


settings = Settings()
