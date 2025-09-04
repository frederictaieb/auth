from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl
from typing import List

class Settings(BaseSettings):
    DATABASE_URL: str
    JWT_SECRET: str
    JWT_ALG: str = "HS256"
    ACCESS_TOKEN_EXPIRES_MIN: int = 15
    REFRESH_TOKEN_EXPIRES_DAYS: int = 7
    BACKEND_CORS_ORIGINS: AnyHttpUrl | str | List[AnyHttpUrl] = "http://localhost:3000"

    class Config:
        env_file = ".env"
        
settings = Settings()