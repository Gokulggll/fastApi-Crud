from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

# Resolve the project root (python_project/) so .env is found regardless of CWD
BASE_DIR = Path(__file__).resolve().parents[2]
ENV_FILE = BASE_DIR / ".env"


class Settings(BaseSettings):
    PROJECT_NAME: str 
    API_V1_STR: str 
    DATABASE_URL: str
    SECRET_KEY: str 
    ALGORITHM: str 
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    REFRESH_TOKEN_EXPIRE_DAYS: int
    BACKEND_CORS_ORIGINS:str

    # SMTP / Email
    SMTP_HOST: str | None = None
    SMTP_PORT: int = 465
    SMTP_USERNAME: str | None = None
    SMTP_PASSWORD: str | None = None
    SMTP_USE_SSL: bool = True
    SMTP_USE_TLS: bool = False
    MAIL_FROM: str | None = None

    # Email OTP settings
    EMAIL_OTP_EXPIRE_MINUTES: int = 10
    EMAIL_OTP_LENGTH: int = 6
    EMAIL_OTP_RESEND_INTERVAL_SECONDS: int = 60
    EMAIL_OTP_MAX_ATTEMPTS: int = 5
    
    # Redis settings for rate limiting
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    
    # Rate limiting settings (requests per minute)
    RATE_LIMIT_LOGIN: str 
    RATE_LIMIT_REFRESH: str 
    RATE_LIMIT_SEND_OTP: str 
    RATE_LIMIT_VERIFY_OTP: str 
    RATE_LIMIT_DEFAULT: str

    # Redis settings for caching
    REDIS_CACHE_EXPIRE_SECONDS: int = 300 # 5 minutes default

    model_config = SettingsConfigDict(
        env_file=str(ENV_FILE), 
        env_file_encoding="utf-8", 
        case_sensitive=False,
        extra='ignore'
    )


settings = Settings()
