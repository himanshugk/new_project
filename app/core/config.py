from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "project_name"
    DB_USER: str = "postgres"
    DB_PASS: str = "password"
    DB_NAME: str = "projectdb"
    DB_HOST: str = "db"
    DB_PORT: str = "5432"
    SECRET_KEY: str = "your_jwt_secret"   # ✅ Added this line

    class Config:
        env_file = ".env"

settings = Settings()
