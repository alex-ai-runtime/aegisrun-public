"""Runtime configuration for the AegisRun API gateway."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Loads safe runtime settings from environment variables or .env."""

    service_name: str = "aegisrun-gateway"
    environment: str = "dev"
    version: str = "0.1.0"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="AEGISRUN_",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Returns one cached settings instance per process."""
    return Settings()
