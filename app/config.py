from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

# Get project root
DOTENV_PATH = Path(__file__).resolve().parent.parent / ".env"

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://username:password@localhost:5432/job_tracker_db"

    model_config = SettingsConfigDict(
        env_file=DOTENV_PATH,
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
