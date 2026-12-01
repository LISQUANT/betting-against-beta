import pandas as pd
from pathlib import Path

# LOAD THE CALCULATED BETAS FROM THE PREVIOUS STEP

folder_path =  Path('intermediary_steps') 
calculated_betas_path = folder_path / '1_calculated_betas.csv'
df_betas = pd.read_csv(calculated_betas_path)


# BETAS DATA SANITIZATION & FORMATTING

# Remove stocks with missing betas
df_betas = df_betas.dropna(subset=['Beta']).copy()
# Sort stocks from lowest to highest beta
df_betas = df_betas.sort_values('Beta')


# SPLIT THE COMPANIES INTO TEN GROUPS BASED ON THEIR BETA 

df_betas['Beta_Group'] = pd.qcut(
    df_betas['Beta'].rank(method='first'),
    q=10,
    labels=range(1, 11)
)


#DISPLAY RESULTS

print("\n--- BETAS RANKING ---")
print(df_betas)


# SAVE ALL STOCKS WITH THEIR RESPECTIVE BETA GROUPS 

beta_groups_path = folder_path / '2_beta_groups.csv'
df_betas.to_csv( beta_groups_path, index=False)
print(f"\nAll beta groups successfully saved in {beta_groups_path}")