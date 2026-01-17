from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application configuration settings.

    Values can be overridden using environment variables
    or a .env file.
    """

    APP_NAME: str = "Address Book API"
    DATABASE_URL: str = "sqlite:///./addressesdb"
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
