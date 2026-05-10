from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    MLS_USERNAME: str = ""
    MLS_PASSWORD: str = ""
    NTRIES_USERNAME: str = ""
    NTRIES_PASSWORD: str = ""
    DATABASE_URL: str = ""

settings = Settings()
