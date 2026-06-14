from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "FastAPI App"
    DEBUG: bool = True

    # Database - SQLite assíncrono (para desenvolvimento)
    DATABASE_URL: str = "sqlite+aiosqlite:///./fastapi_app.db"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
