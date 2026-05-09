from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Service Hub Pro API"
    environment: str = "development"
    jwt_secret: str = "change-me"
    jwt_algorithm: str = "HS256"
    database_url: str = "postgresql+psycopg://service_hub:service_hub@db:5432/service_hub"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
