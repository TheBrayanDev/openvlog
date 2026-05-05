from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./vlog.db"
    API_KEYS: Optional[str] = ""

    class Config:
        env_file = ".env"


settings = Settings()
