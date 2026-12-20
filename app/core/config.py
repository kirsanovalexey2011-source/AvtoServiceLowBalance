from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AutoFlow"
    app_env: str = "development"
    secret_key: str = "development-only-change-me"
    database_url: str = "sqlite:///./autoflow.db"
    platform_admin_email: str | None = None
    smtp_host: str | None = None
    smtp_port: int = 587
    smtp_username: str | None = None
    smtp_password: str | None = None
    smtp_from_email: str | None = None
    smtp_use_tls: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @model_validator(mode="after")
    def validate_production_configuration(self):
        if self.app_env.lower() != "production":
            return self

        if self.secret_key == "development-only-change-me" or len(self.secret_key) < 32:
            raise ValueError("Production requires a unique SECRET_KEY with at least 32 characters")

        if self.database_url.startswith("sqlite"):
            raise ValueError("Production must use PostgreSQL, not SQLite")

        if not (self.platform_admin_email or "").strip():
            raise ValueError("Production requires PLATFORM_ADMIN_EMAIL")

        smtp_values = (
            self.smtp_host,
            self.smtp_username,
            self.smtp_password,
            self.smtp_from_email,
        )
        if any(not (value or "").strip() for value in smtp_values):
            raise ValueError(
                "Production requires SMTP_HOST, SMTP_USERNAME, SMTP_PASSWORD and SMTP_FROM_EMAIL"
            )

        if not 1 <= self.smtp_port <= 65535:
            raise ValueError("SMTP_PORT must be between 1 and 65535")

        return self


settings = Settings()
