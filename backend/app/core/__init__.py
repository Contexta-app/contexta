"""
Core package
Contains configuration, settings, and utilities
"""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Resolve .env relative to this file so Settings() works regardless of CWD.
# __file__ = backend/app/core/__init__.py  →  .parent x4 = repo root
_ENV_FILE = Path(__file__).resolve().parent.parent.parent.parent / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(_ENV_FILE),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Database
    database_url: str

    # Redis / Queue
    redis_url: str
    redis_port: int = 6379

    # Storage (LocalStack locally, Supabase Storage in production)
    aws_endpoint_url: str
    aws_access_key_id: str
    aws_secret_access_key: str
    aws_region: str
    s3_bucket_name: str

    # Supabase (production storage — local uses LocalStack)
    supabase_url: str = ""
    supabase_key: str = ""
    supabase_storage_bucket: str = ""

    # AI
    openai_api_key: str
    gemini_api_key: str

    # Auth
    clerk_secret_key: str

    # App
    environment: str = "development"
    debug: bool = True
    api_port: int = 8000
    allowed_origins: str


settings = Settings()  # type: ignore[call-arg]
