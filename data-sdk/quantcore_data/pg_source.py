import os
from datetime import date
import pandas as pd
import psycopg2
from .base import DataFeed


class PGSource(DataFeed):
    def __init__(
        self,
        host: str = None,
        port: int = None,
        database: str = None,
        user: str = None,
        password: str = None,
        table: str = "market_daily",
    ):
        self.host = host or os.getenv("PG_HOST", "localhost")
        self.port = port or int(os.getenv("PG_PORT", "5432"))
        self.database = database or os.getenv("PG_TRADING_DB", "quant_trading")
        self.user = user or os.getenv("PG_USER", "postgres")
        self.password = password or os.getenv("PG_PASSWORD", "postgres")
        self.table = table

    @property
    def name(self) -> str:
        return "postgres"

    def _connect(self):
        return psycopg2.connect(
            host=self.host,
            port=self.port,
            dbname=self.database,
            user=self.user,
            password=self.password,
        )

    def fetch(
        self, symbol: str, start: date, end: date, exchange: str = "SZ"
    ) -> pd.DataFrame:
        conn = self._connect()
        try:
            query = f"""
                SELECT
                    trade_date as datetime,
                    open, high, low, close,
                    volume, amount
                FROM {self.table}
                WHERE symbol = %s
                  AND trade_date >= %s
                  AND trade_date <= %s
                ORDER BY trade_date ASC
            """
            df = pd.read_sql(
                query,
                conn,
                params=(symbol, start, end),
                parse_dates=["datetime"],
            )
            return df
        finally:
            conn.close()

    def get_stock_list(self) -> pd.DataFrame:
        conn = self._connect()
        try:
            query = "SELECT symbol, name, exchange FROM market_stock_info WHERE is_active = true"
            return pd.read_sql(query, conn)
        finally:
            conn.close()
