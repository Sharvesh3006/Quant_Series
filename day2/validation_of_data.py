import pandas as pd
import numpy as np
# Validating SPY dataset 
data = pd.read_csv("day01/spy_ohlcv.csv", index_col=0, parse_dates=True)
# displaying the first five observations
print("SPY Market Data:")
print(data.head())

#dispaly the dataset dimensions
print("\nDataset Shape")
print(data.shape)

#display column
print("\nColumns:")
print(data.columns.tolist())

#Calculation of simple daily returns 
data["Simple_Return"] = data["Close"].pct_change()

#Display closing prices and returns
print("\nSimple Daily Returns:")
print(data[["Close","Simple_Return"]].tail(10))

#Log-Returns
data["Log_Return"] = np.log(data["Close"]/data["Close"].shift(1))
#Return types
print("\nSimple and Log returns:")
print(data[["Close","Simple_Return", "Log_Return"]].tail(10))

#Validation of Log-returns and simple-returns
exp_lg_vl = np.log1p(data["Simple_Return"])
print("\nReturn Validation:")
print("Log returns match expected values:", 
      np.allclose(data["Log_Return"].iloc[1:],
                  exp_lg_vl.iloc[1:],
                  equal_nan = True))
print("Missing simple returns:",data["Simple_Return"].isna().sum())

#valid daily return selection
returns = data["Simple_Return"].dropna()

#Statistical analysis
print("Simple Return Statistics:\n")
print("Valid_Observations",len(returns))
print(f"Mean daily return: {returns.mean():.6f}")
print(f"Median daily return: {returns.median():.6f}")
print(f"Daily return standard deviation: {returns.std():.6f}")
print(f"Minimum daily return: {returns.min():.6f}")
print(f"Maximum daily return: {returns.max():.6f}")
#Missing values
print('\n')
print("Missing Return values:")
print("Simple returns:", data["Simple_Return"].isna().sum())
print("Log returns:",data["Log_Return"].isna().sum())
