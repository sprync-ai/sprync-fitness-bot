"""Application configuration and settings."""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # API Configuration
    API_TITLE: str = "Sprync AI Fitness Coaching Chatbot"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "AI-powered fitness coaching chatbot for personalized workout and nutrition guidance"

    # Server Configuration
    DEBUG: bool = False
    ALLOWED_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:8000",
        "https://sprync-fitness-bot.onrender.com",
    ]

    # LLM Configuration (placeholder for future LLM integration)
    LLM_MODEL: str = "gpt-4-turbo"
    LLM_TEMPERATURE: float = 0.7
    LLM_MAX_TOKENS: int = 1500

    # Session Configuration
    MAX_CONVERSATION_HISTORY: int = 100
    SESSION_TIMEOUT_MINUTES: int = 1440  # 24 hours

    class Config:
        """Pydantic config."""

        env_file = ".env"
        case_sensitive = True


settings = Settings()
