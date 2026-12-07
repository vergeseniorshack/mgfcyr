# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    clickhouse_host: str = "clickhouse"
    clickhouse_port: int = 8123
    clickhouse_database: str = "zumboww"
    app_name: str = "Market Data API"
    debug: bool = False

    model_config = {"env_prefix": "CH_", "env_file": ".env"}


settings = Settings()
