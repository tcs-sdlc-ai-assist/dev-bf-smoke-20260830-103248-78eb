"""Load application configuration from the environment."""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Represent runtime configuration for the catalog service."""

    database_url: str | None = None
    cors_origins: str = "http://localhost:5173"
    seed_on_startup: bool = True
    port: int = 8000
    demo_access_token: str = "lantern-demo-token"
    demo_account_id: str = "11111111-1111-1111-1111-111111111111"
    demo_adult_profile_id: str = "22222222-2222-2222-2222-222222222222"
    demo_kids_profile_id: str = "33333333-3333-3333-3333-333333333333"
    manifest_base_url: str = "https://media.example.invalid"
    manifest_signing_secret: str = "development-manifest-signing-secret"
    drm_license_server_base_url: str = "https://drm.example.invalid"
    session_ttl_seconds: int = 15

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
