import numpy as np
import pandas as pd


def prepare_price_df(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")
    return df


def add_returns(df: pd.DataFrame) -> pd.DataFrame:
    df = prepare_price_df(df)

    df["daily_return"] = df["adj_close"].pct_change()
    df["log_return"] = np.log(df["adj_close"] / df["adj_close"].shift(1))

    return df


def period_return(df: pd.DataFrame, start_date: str, end_date: str) -> float:
    start_price, end_price = _get_period_prices(df, start_date, end_date)

    if start_price is None or end_price is None:
        return float("nan")

    return end_price / start_price - 1


def period_log_return(df: pd.DataFrame, start_date: str, end_date: str) -> float:
    start_price, end_price = _get_period_prices(df, start_date, end_date)

    if start_price is None or end_price is None:
        return float("nan")

    return np.log(end_price / start_price)


def monthly_returns(df: pd.DataFrame) -> pd.DataFrame:
    return _resampled_returns(df, freq="ME", column_name="monthly_return", log=False)


def monthly_log_returns(df: pd.DataFrame) -> pd.DataFrame:
    return _resampled_returns(df, freq="ME", column_name="monthly_log_return", log=True)


def yearly_returns(df: pd.DataFrame) -> pd.DataFrame:
    return _resampled_returns(df, freq="YE", column_name="yearly_return", log=False)


def yearly_log_returns(df: pd.DataFrame) -> pd.DataFrame:
    return _resampled_returns(df, freq="YE", column_name="yearly_log_return", log=True)


def _get_period_prices(
    df: pd.DataFrame,
    start_date: str,
    end_date: str
) -> tuple[float | None, float | None]:
    df = prepare_price_df(df)

    start_date = pd.to_datetime(start_date)
    end_date = pd.to_datetime(end_date)

    period_df = df[(df["date"] >= start_date) & (df["date"] <= end_date)]

    if period_df.empty or len(period_df) < 2:
        return None, None

    start_price = period_df["adj_close"].iloc[0]
    end_price = period_df["adj_close"].iloc[-1]

    return start_price, end_price


def _resampled_returns(
    df: pd.DataFrame,
    freq: str,
    column_name: str,
    log: bool = False
) -> pd.DataFrame:
    df = prepare_price_df(df)
    df = df.set_index("date")

    price = df["adj_close"].resample(freq).last()

    if log:
        returns = np.log(price / price.shift(1))
    else:
        returns = price.pct_change()

    return returns.reset_index(name=column_name)