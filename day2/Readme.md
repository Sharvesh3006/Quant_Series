# Day 4/90 — Daily Returns and Statistical Analysis

## Objective
Calculate and analyze simple daily returns and logarithmic returns using historical SPY market data. Validate the calculations and evaluate the statistical properties of the observed returns.

## Dataset
- **Asset:** SPY ETF
- **Data source:** Yahoo Finance
- **Input file:** `../day01/spy_ohlcv.csv`
- **Price observations:** 23
- **Valid daily return observations:** 22
- **Data format:** CSV containing Open, High, Low, Close, and Volume.

The analysis uses the saved dataset from Day 3 rather than downloading new data, allowing the results to be reproduced using the same input.

## Methodology

### 1. Load Market Data
Loaded the saved OHLCV dataset using pandas, with the Date column parsed as a datetime index.

### 2. Calculate Simple Daily Returns
Simple returns measure the percentage change between consecutive closing prices.

Formula:

`R_t = (P_t / P_(t-1)) - 1`

### 3. Calculate Logarithmic Daily Returns
Logarithmic returns measure the natural logarithm of the ratio between consecutive closing prices.

Formula:

`r_t = ln(P_t / P_(t-1))`

For positive prices, the relationship between the two return types is:

`r_t = ln(1 + R_t)`

### 4. Validate Return Calculations
Compared calculated logarithmic returns with the values obtained from `ln(1 + Simple_Return)`.

**Result: PASS**

The validation returned `True`.

### 5. Calculate Descriptive Statistics
Calculated the mean, median, standard deviation, minimum, and maximum of the valid simple daily returns.

## Results

| Metric | Result |
|---|---:|
| Price observations | 23 |
| Valid daily returns | 22 |
| Mean daily return | 0.000343 |
| Median daily return | 0.002314 |
| Daily return standard deviation | 0.006061 |
| Minimum daily return | -0.011810 |
| Maximum daily return | 0.007395 |
| Missing simple returns | 1 |
| Missing log returns | 1 |
| Log-return validation | PASS |

Returns are represented as decimal values. Multiplying a return by 100 converts it to a percentage.

## Findings

1. The mean daily simple return was approximately **0.0343%**.
2. The median daily simple return was approximately **0.2314%**.
3. The standard deviation of daily returns was approximately **0.6061%**.
4. The worst observed daily return was **-1.1810%**.
5. The best observed daily return was **+0.7395%**.
6. Both return series contained one missing value because the first closing price has no preceding closing price.

The mean is lower than the median, indicating that negative observations influenced the average. However, the small sample limits the conclusions that can be drawn from this difference.

## Limitations

- The analysis contains only 22 valid daily returns.
- The results describe this historical sample and do not establish reliable long-term expected returns.
- Standard deviation measures dispersion but does not capture every aspect of financial risk.
- Historical performance does not guarantee future results.

## Technologies Used
- Python
- pandas
- NumPy
- CSV data handling
- Yahoo Finance historical market data

## Next Steps
- Analyze the distribution of daily returns.
- Calculate rolling volatility.
- Explore additional risk metrics.
- Extend the dataset for more robust statistical analysis.

---

**Series:** 90 Days of Quantitative Finance  
**Day:** 4/90