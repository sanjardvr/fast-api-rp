import os
from datetime import timedelta
from pathlib import Path

from pydantic import BaseModel
from pydantic import PostgresDsn
from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__).parent.parent

class PostgresDatabaseSettings(BaseModel):
    """
    Database connection settings.
    """

    name: str = os.getenv("POSTGRES_DB", "test_database")
    user: str = os.getenv("POSTGRES_USER", "postgres")
    password: str = os.getenv("POSTGRES_PASSWORD", "postgres")
    host: str = os.getenv("DB_HOST", "localhost")
    port: int = int(os.getenv("DB_PORT", "5432"))
    url: PostgresDsn = (
        f"postgresql+asyncpg://{user}:{password}@{host}:{port}/{name}"  # type: ignore
    )


class PaginationSettings(BaseModel):
    max_entities_per_page: int = 100



class Settings(BaseSettings):
    """
    Main app settings.
    """

    pagination: PaginationSettings = PaginationSettings()
    postgres: PostgresDatabaseSettings = PostgresDatabaseSettings()


settings = Settings()