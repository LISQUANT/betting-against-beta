import pandas as pd
import numpy as np
from pathlib import Path

# LOAD THE BETA GROUPS FROM THE PREVIOUS STEP

folder_path = Path('intermediary_steps') 
beta_groups_path = folder_path / '2_beta_groups.csv'
df_betas = pd.read_csv(beta_groups_path)


""" 
We currently have:
df_betas: Stock / Beta / Beta Group (rows represent different stocks)

We want to add a 'Stock_Weight' column to df_betas

We will create a new df, df_groups:
df_groups: Beta Group / Average Beta / Num Stocks / Inverse Beta / Weight / Stocks Weight (rows represent different beta groups)

We will add that 'Stocks Weight' column to df_betas 
"""


# GET STOCKS WEIGHT OF EACH GROUP 

# Calculate the average beta of each group
df_groups = df_betas.groupby('Beta_Group')['Beta'].mean().reset_index()
df_groups = df_groups.rename(columns={'Beta': 'Average_Beta'})

# Calculate the number of stocks in each group
num_stocks = df_betas.groupby('Beta_Group').size() 
df_groups['Num_Stocks'] = df_groups['Beta_Group'].map(num_stocks)

# Calculate the inverse beta
# Negative inverse beta for groups 6-10 (we want to short high-beta stocks)
df_groups['Inverse_Beta'] = np.where(
    df_groups['Beta_Group'] >= 6,
    -1 / df_groups['Average_Beta'],
    1 / df_groups['Average_Beta']
)

# Calculate the weight of each group
# Each group's Beta contribution: Weight * Beta = (1 / (5 * Beta)) * Beta = 0.20
# Summing across all 5 groups yields a total Beta of +1.0 (Long) and -1.0 (Short)
df_groups['Weight'] = df_groups['Inverse_Beta'] / 5

# Calculate the weight of each stock within the group 
# Equal-weight all stocks within the same beta group
df_groups['Stocks_Weight'] = df_groups['Weight'] / df_groups['Num_Stocks']

# Save group-level summary for audit and diagnostics
group_weights_path = folder_path / 'final_portfolio_group_weights.csv'
df_groups.to_csv(group_weights_path, index=False)


# ADD THE INDIVIDUAL STOCK WEIGHTS TO df_betas

df_betas = df_betas.merge(
    df_groups[['Beta_Group', 'Stocks_Weight']],
    on='Beta_Group',
    how='left'
)


#DISPLAY RESULTS

print("\n--- WEIGHTS OF BETAS ---")
print(df_betas)


# SAVE THE FINAL PORTFOLIO WEIGHTS

stock_weights_path = folder_path / '3_final_portfolio_weights.csv'
df_betas.to_csv(stock_weights_path, index=False)
print(f"\nPortfolio weights successfully saved in {stock_weights_path}")