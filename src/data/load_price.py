import pandas as pd

from src.data.db import get_connection


def load_price(ticker: str) -> pd.DataFrame:
    conn = get_connection()

    df = pd.read_sql_query("""
    SELECT *
    FROM prices
    WHERE ticker = ?
    ORDER BY date
    """, conn, params=(ticker,))

    conn.close()

    return df
