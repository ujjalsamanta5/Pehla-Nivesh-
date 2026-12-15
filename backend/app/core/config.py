from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    llm_enabled: bool = False
    llm_api_key: str = ""
    database_url: str = "sqlite:///./dev.db"
    class Config:
        env_file = ".env"

settings = Settings()
