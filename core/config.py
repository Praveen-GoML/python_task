from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "Ticket Management System"
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/ticket_db"
    AWS_DEMO_MODE: str = "true"
    DATABASE_READY: str = "true"

    BEDROCK_MODEL_ID: str = ""

    AWS_SECRET_KEY: str = ""
    AWS_ACCESS_KEY: str = ""

    AWS_REGION: str = "us-east-1"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

settings = Settings()


