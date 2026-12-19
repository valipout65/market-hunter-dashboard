from enum import StrEnum

from pydantic_settings import BaseSettings, SettingsConfigDict


class TradingMode(StrEnum):
    PAPER = "PAPER"
    LIVE = "LIVE"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="HAMED_",
        extra="ignore",
    )

    app_name: str = "HAMED AI TRADER"
    environment: str = "development"
    trading_mode: TradingMode = TradingMode.PAPER
    live_trading_enabled: bool = False
    market_data_max_age_seconds: int = 15


settings = Settings()
