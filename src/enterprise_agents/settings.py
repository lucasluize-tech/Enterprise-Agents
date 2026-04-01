from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Required
    anthropic_api_key: str

    # Database
    database_url: str = (
        "postgresql+asyncpg://enterprise:enterprise_dev@localhost:5432/enterprise_agents"
    )

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # Application
    environment: Literal["development", "staging", "production"] = "development"
    log_level: str = "INFO"
    debug: bool = False

    # AI Model defaults
    orchestrator_model: str = "claude-opus-4-6"
    worker_model: str = "claude-sonnet-4-6"
    quality_gate_model: str = "claude-haiku-4-5"

    # Context window limits (50% of model max)
    max_context_tokens_sonnet: int = 100_000
    max_context_tokens_opus: int = 500_000
    max_context_tokens_haiku: int = 100_000

    # Budget
    default_pipeline_budget_usd: float = 5.00
    daily_budget_cap_usd: float = 50.00

    # Observability
    langfuse_public_key: str = ""
    langfuse_secret_key: str = ""
    langfuse_host: str = "https://cloud.langfuse.com"

    # Publishing (optional)
    youtube_api_key: str = ""
    resend_api_key: str = ""
    late_api_key: str = ""

    # SEO (optional)
    dataforseo_login: str = ""
    dataforseo_password: str = ""


@lru_cache
def get_settings() -> Settings:
    """Cached settings instance."""
    return Settings()
