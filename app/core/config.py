from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str = "FIX Trade Log Analyzer"
    environment: str = "development"

settings = Settings()
