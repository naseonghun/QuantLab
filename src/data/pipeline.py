from datetime import datetime, timedelta

import pandas as pd
import yfinance as yf

from src.data.tickers import TICKERS # tickers.py에서 TICKERS를 가져옵니다. TICKERS는 우리가 관심 있는 주식의 티커 심볼을 담고 있는 리스트입니다.
from src.data.db import create_tables, get_connection, get_last_date


def get_start_date(ticker: str) -> str: # 최근 티커 갱신하는 함수 ticker: str) -> str: # 최근 티커 갱신하는 함수 
    last_date = get_last_date(ticker)   #  ticker: str은 함수가 ticker라는 매개변수를 받고, 그 타입이 문자열(str)임을 나타냅니다. -> str은 함수가 문자열을 반환함을 나타냅니다.

    if last_date is None:  # 만약 최근 날짜가 없으면 
        return "2020-01-01"

    next_day = datetime.strptime(last_date, "%Y-%m-%d") + timedelta(days=1)
    return next_day.strftime("%Y-%m-%d")


def download_price(ticker: str, start: str) -> pd.DataFrame:
    df = yf.download(
        ticker,
        start=start,
        progress=False,
        auto_adjust=False
    )

    if df.empty:
        return pd.DataFrame()

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()

    df = df.rename(columns={
        "Date": "date",
        "Open": "open",
        "High": "high",
        "Low": "low",
        "Close": "close",
        "Adj Close": "adj_close",
        "Volume": "volume",
    })

    df["ticker"] = ticker
    df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d")

    return df[[
        "date",
        "ticker",
        "open",
        "high",
        "low",
        "close",
        "adj_close",
        "volume",
    ]]


def save_to_db(df: pd.DataFrame):
    if df.empty:
        return 0

    conn = get_connection()
    cur = conn.cursor()

    rows = df.to_records(index=False).tolist()

    cur.executemany("""
    INSERT OR IGNORE INTO prices
    (date, ticker, open, high, low, close, adj_close, volume)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, rows)

    saved_count = cur.rowcount

    conn.commit()
    conn.close()

    return saved_count


def update_price(ticker: str) -> int:
    start = get_start_date(ticker)
    print(f"{ticker} | start: {start}")

    df = download_price(ticker, start)
    saved = save_to_db(df)

    print(f"{ticker} | saved rows: {saved}")
    return saved


def main():
    create_tables()

    for ticker in TICKERS:
        try:
            update_price(ticker)
        except Exception as e:
            print(f"{ticker} | failed: {e}")

if __name__ == "__main__":
    main()