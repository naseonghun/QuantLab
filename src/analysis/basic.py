from src.data.load_price import load_price
from src.analysis.returns import (
    add_returns,
    period_return,
    period_log_return,
    monthly_returns,
    monthly_log_returns,
    yearly_returns,
    yearly_log_returns,
)


def main():
    df = load_price("QQQ")

    df = add_returns(df)
    print(df.tail(3))

    r = period_return(df, "2024-01-01", "2024-12-31")
    print("구간 수익률:", r)
    
    log_r = period_log_return(df, "2024-01-01", "2024-12-31")
    print("구간 로그 수익률:", log_r)

    monthly = monthly_returns(df)
    print(monthly.tail())

    monthly_log = monthly_log_returns(df)
    print(monthly_log.tail())


    yearly = yearly_returns(df)
    print(yearly.tail())

    yearly_log = yearly_log_returns(df)
    print(yearly_log.tail())


if __name__ == "__main__":
    main()