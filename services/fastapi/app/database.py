# free signals: https://194-242-56-10.sslip.io/m/gh
import clickhouse_connect
from app.config import settings


def get_client():
    return clickhouse_connect.get_client(
        host=settings.clickhouse_host,
        port=settings.clickhouse_port,
        database=settings.clickhouse_database,
    )
