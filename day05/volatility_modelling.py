import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt

from pathlib import Path

def fetch_market_data(ticker, start_date, end_date):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    file_path=DATA_DIR/f"{ticker}_{start_date}_{end_date}.csv"
    if file_path.exists():
        print("Loading cached market data...")
        return pd.read_csv(file_path,index_col=0, parse_dates=True)
    print(f"Downloading historical data for {ticker}...")
    try:
        data =yf.download(ticker,start=start_date,end=end_date,interval="1d", auto_adjust=True,progress=False)
    except Exception as error:
        raise RuntimeError(f"Market data download failed: {error}") from error
    if data.empty:
        raise ValueError("No market data received.")
    if isinstance(data.columns, pd.MultiIndex):
        data.columns=data.columns.get_level_values(0)
    data=data[["Open", "High", "Low", "Close", "Volume"]]
    data=data.sort_index()
    data.to_csv(file_path)
    print(f"Market data saved to: {file_path}")
    return data

TICKER = "SPY"
START_DATE = "2021-12-20"
END_DATE = "2026-12-20"
TRADING_DAYS = 252
ROLLING_WINDOWS = [21,63,252]
EWMA_LAMBDA = 0.94
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"

def validate_market_data(data):
    print("\nData Quality Validation")
    print("-"*50)
    checks = {"Empty dataset" :data.empty, "Missing values" : int(data.isna().sum().sum()),
               "Duplicate timestamps": int(data.index.duplicated().sum()),
               "Invalid timestamps": int(data.index.isna().sum()),
               "Non-finite values": int((~np.isfinite(data.to_numpy())).sum()),
                "Non-positive prices": int((data[["Open","High","Low","Close"]] <=0).sum().sum()),
                "Negative volume":int((data["Volume"]<0).sum()),
                "Invalid OHLC relationships": int(
    (
        (data["High"] < data["Low"]) |
        (data["High"] < data["Open"]) |
        (data["High"] < data["Close"]) |
        (data["Low"] > data["Open"]) |
        (data["Low"] > data["Close"])
    ).sum()
),

"Incorrect chronological order":
    not data.index.is_monotonic_increasing
    }
    for name, value in checks.items():
         print(f"{name}:{value}")
    if any(checks.values()):
         raise ValueError("Market data validation failed.")
    print("\nAll data quality checks passed.")
    return data

def compute_returns(data):
    data=data.copy()
    data["Simple_Return"]=data["Close"].pct_change(fill_method=None)
    data["Log_Return"]=np.log(data["Close"]/data["Close"].shift(1))
    data=validate_returns(data)
    print("\nReturn Computation")
    print("-"*50)
    print(f"Total price observations: {len(data)}")
    print(f"Valid simple returns: "
          f"{data['Simple_Return'].count()}")
    print(f"Valid log returns: "
          f"{data['Log_Return'].count()}"
    )
    print("\nFirst five observation:")
    print(data[["Close","Simple_Return", "Log_Return"]].head())
    return data

def validate_returns(data):
    simple=data["Simple_Return"].iloc[1:]
    log=data["Log_Return"].iloc[1:]
    checks={
        "Expected initial NaN" :bool(
            data[["Simple_Return", "Log_Return"]].iloc[0].isna().all()
        ),
        "Correct return count":bool(simple.count() ==len(data)-1 and log.count()==len(data)-1),
        "Finite simple returns": bool(
            np.isfinite(simple).all()
        ),
        "Finite log returns":bool(
            np.isfinite(log).all()
        ),
        "Valid simple return range": bool(
            (simple > -1).all()
        ),

        "Return conversion consistency": np.allclose(
            np.log1p(simple),
            log,
            rtol=1e-9,
            atol=1e-12
        ),
        "Cumulative return consistency": np.isclose(
            log.sum(),np.log(
                data["Close"].iloc[-1]/
                data["Close"].iloc[0]
            ),
            rtol=1e-9,
            atol=1e-12
        )
    }
    print("\nMathematical Return Validation")
    print("-"*50)

    for name, status in checks.items():
        print(f"{name}:{status}")
    if not all(checks.values()):
        raise ValueError("Return validation failed.")
    print("\nAll return validation checks passed.")
    return data

def historical_volatility(data):
    returns = data["Log_Return"].dropna()

    if len(returns) < 2:
        raise ValueError(
            "Insufficient observations for volatility estimation."
        )

    mean_return = returns.mean()

    daily_variance = returns.var(ddof=1)

    daily_volatility = np.sqrt(daily_variance)

    annualized_variance = daily_variance * TRADING_DAYS

    annualized_volatility = (
        daily_volatility * np.sqrt(TRADING_DAYS)
    )

    results = {
        "Observations": len(returns),
        "Mean_Daily_Return": mean_return,
        "Daily_Variance": daily_variance,
        "Daily_Volatility": daily_volatility,
        "Annualized_Variance": annualized_variance,
        "Annualized_Volatility": annualized_volatility
    }

    print("\nHistorical Volatility Estimation")
    print("-" * 50)

    print(f"Observations: {len(returns)}")
    print(f"Mean daily return: {mean_return:.6%}")
    print(f"Daily variance: {daily_variance:.10f}")
    print(f"Daily volatility: {daily_volatility:.6%}")
    print(f"Annualized variance: {annualized_variance:.10f}")
    print(f"Annualized volatility: {annualized_volatility:.6%}")

    return results



def main():
    data=fetch_market_data(TICKER, START_DATE, END_DATE)
    data=validate_market_data(data)
    data=compute_returns(data)
    historical_results = historical_volatility(data)
    print("\nMarket Data Overview")
    print("-" * 50)
    print(f"Ticker: {TICKER}")
    print(f"Total observations: {len(data)}")
    print(f"Start date: {data.index.min()}")
    print(f"End date: {data.index.max()}")
    print(f"Dataset shape: {data.shape}")

    print("\nFirst five observations:")
    print(data.head())

    print("\nLast five observations:")
    print(data.tail())
    print("\nData types:")
    print(data.dtypes)

if __name__=="__main__":
    main()