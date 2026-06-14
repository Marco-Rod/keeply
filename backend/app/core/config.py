# backend/app/core/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "Keeply API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Esto cargará automáticamente un archivo .env si existe
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)

settings = Settings()