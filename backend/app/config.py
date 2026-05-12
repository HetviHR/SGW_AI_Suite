from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"

class Settings(BaseSettings):
    app_name: str = "SGW AI Suite Backend"
    debug: bool = False
    database_url: str = "sqlite:///./sgw_ai_suite.db"
    upload_dir: Path = UPLOAD_DIR

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
