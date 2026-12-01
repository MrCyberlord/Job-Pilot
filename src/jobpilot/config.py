"""Provider-agnostic LLM configuration loaded from the project-root ``.env``."""

from functools import lru_cache
from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]
ENV_FILE = PROJECT_ROOT / ".env"


class Settings(BaseSettings):
    """Typed settings for any OpenAI-compatible LLM endpoint."""

    model_config = SettingsConfigDict(
        env_prefix="LLM_",
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
        protected_namespaces=(),
    )

    base_url: str = "https://generativelanguage.googleapis.com/v1beta/openai/"
    api_key: SecretStr = SecretStr("")
    model: str = ""
    timeout_s: int = Field(default=30, gt=0)
    max_retries: int = Field(default=4, ge=0)


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance (no network or client setup)."""
    return Settings()
