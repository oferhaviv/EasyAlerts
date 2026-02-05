from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    port: int = 8080

    # Telegram
    telegram_bot_token: str = ""
    telegram_webhook_secret: str = ""  # optional

    # MVP behavior
    poll_symbols_default: str = "AAPL,TSLA,MSFT"  # comma-separated


settings = Settings()
