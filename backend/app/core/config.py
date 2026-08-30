"""Load application configuration from the environment."""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Represent runtime configuration for the catalog service."""

    database_url: str | None = None
    cors_origins: str = "http://localhost:5173"
    seed_on_startup: bool = True
    port: int = 8000

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def resolved_database_url(self) -> str:
        """Return the configured URL or a local file-backed SQLite URL."""
        if self.database_url:
            return self.database_url
        database_path = Path(__file__).resolve().parents[2] / ".runtime" / "catalog.db"
        return f"sqlite+aiosqlite:///{database_path.as_posix()}"

    @property
    def cors_origin_list(self) -> list[str]:
        """Split the configured comma-separated CORS origins."""
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


settings = Settings()
