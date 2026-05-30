import os
from pydantic_settings import BaseSettings, SettingsConfigDict

current_dir = os.path.dirname(os.path.abspath(__file__))
env_file_path = os.path.join(current_dir, ".env")

class Settings(BaseSettings):

    DATABASE_URL: str
    
    model_config = SettingsConfigDict(
        env_file=env_file_path,
        extra="ignore"
    )

Config = Settings()