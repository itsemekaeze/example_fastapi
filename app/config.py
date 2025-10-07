from pydantic_settings import BaseSettings
from typing import Optional



class Settings(BaseSettings):
    database_hostname: Optional[str] = "localhost"
    database_password: Optional[str] = "1234"
    database_port: Optional[str] = "5432"
    database_name: Optional[str] = "fastapi"
    database_username: Optional[str] = "postgres"
    secret_key: Optional[str] = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7" 
    algorithm: Optional[str] = "HS256"
    access_token_expire_minutes: Optional[int] = 30

    class Config:
        env_file = ".env"



settings = Settings()