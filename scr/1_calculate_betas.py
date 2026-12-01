import pandas as pd
import numpy as np
from pathlib import Path

# LOAD DATA

csv_path = Path('data')/ 'stoxx600_yahoo_prices.csv'
df_prices = pd.read_csv(csv_path, index_col='Date', parse_dates=True)


# DATA SANITIZATION & FORMATTING

# Ensure dates are sorted from oldest to newest
df_prices = df_prices.sort_index()
# Convert all prices to numeric values
df_prices = df_prices.apply(pd.to_numeric, errors='coerce')
# Remove invalid non-positive prices
df_prices = df_prices.where(df_prices > 0)


# CALCULATE DAILY PERCENTAGE RETURNS

df_returns = df_prices.pct_change(fill_method=None)

# Save daily returns for future steps
folder_path = Path('intermediary_steps')
folder_path.mkdir(parents=True, exist_ok=True)
daily_returns_path = folder_path / 'daily_returns.csv'
df_returns.to_csv(daily_returns_path)


# SEPARATE THE INDEX (MARKET) FROM THE STOCKS 

market_returns = df_returns['INDEX']
stock_returns = df_returns.drop(columns=['INDEX'])


# CALCULATE BETA FOR EACH STOCK

betas = {}

for col in stock_returns.columns:

    stock = stock_returns[col]

    # Using only valid values
    valid = stock.notna() & market_returns.notna()
    stock_valid = stock.where(valid)
    market_valid = market_returns.where(valid)

    # Computing beta 
    cov_stock = stock_valid.cov(market_valid)
    var_market = market_valid.var()
    beta = cov_stock / var_market

    betas[col] = beta


# DISPLAY RESULTS

df_betas = pd.DataFrame(list(betas.items()), columns=['Stock', 'Beta'])
print("\n--- CALCULATED BETAS ---")
print(df_betas)


# SAVE THE CALCULATED BETAS FOR THE NEXT STEP

calculated_betas_path = folder_path / '1_calculated_betas.csv'
df_betas.to_csv(calculated_betas_path, index=False)
print(f"\nBetas successfully saved in {calculated_betas_path}")