
import pandas as pd
from pathlib import Path

# LOAD RETURNS AND WEIGHTS DATA FROM PREVIOUS STEPS

folder_path = Path('intermediary_steps') 
df_betas = pd.read_csv( folder_path / '3_final_portfolio_weights.csv')
df_returns = pd.read_csv( folder_path / 'daily_returns.csv', index_col='Date', parse_dates=True)


# Defragment the DataFrame to improve memory performance
df_returns = df_returns.copy()


# CALCULATE DAILY RETURNS FOR THE WHOLE STRATEGY

# Initialize the strategy column with zeros before accumulating stock returns
df_returns['BAB_Strategy'] = 0.0

for _, row in df_betas.iterrows():
    stock_name = row['Stock']
    weight = row['Stocks_Weight']

    # Add the profit/loss of this specific stock to our total strategy directly
    # Fill missing daily returns with 0 to prevent NaN propagation across the portfolio
    df_returns['BAB_Strategy'] += df_returns[stock_name].fillna(0) * weight


# CALCULATE CUMULATIVE GROWTH (COMPOUND INTEREST)

# Convert raw decimal returns into wealth multipliers (e.g., 0.02 -> 1.02) and compound
df_returns['Cumulative_BAB'] = (1 + df_returns['BAB_Strategy']).cumprod()


# CALCULATE FINAL OVERALL PROFIT/LOSS PERCENTAGE

# Extract final multiplier, subtract initial capital (1), and convert to percentage
final_growth_percentage = (df_returns['Cumulative_BAB'].iloc[-1] - 1) * 100
print(f"Total Strategy Return: {final_growth_percentage:.2f}%\n")


#DISPLAY FINAL RESULTS

print("\n--- FINAL STRATEGY RESULTS ---")
print(df_returns)


# SAVE THE FINAL BACKTESTING RESULTS

results_path = Path('results') / 'final_strategy_results.csv'
results_path.parent.mkdir(parents=True, exist_ok=True)
# Keep index=True (default) so the 'Date' index is preserved in the output CSV
df_returns.to_csv(results_path)
print(f"Backtesting results successfully saved in '{results_path}'!")