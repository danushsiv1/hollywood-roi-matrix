import os
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

# Get directory paths for src/ and project root
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)

csv_path = os.path.join(project_root, 'data', 'movies.csv')
output_path = os.path.join(project_root, 'data', 'movies_segmented.csv')

if not os.path.exists(csv_path):
  raise FileNotFoundError(f'Could not find movies.csv at: {csv_path}')

# 1. Load the cleaned movies dataset
df = pd.read_csv(csv_path)

# 2. Calculate Director Historical ROI Track Record
dir_stats = (
    df.groupby('director')
    .agg(dir_film_count=('title', 'count'), dir_avg_roi=('roi_pct', 'mean'))
    .reset_index()
)

df = pd.merge(df, dir_stats, on='director', how='left')

# 3. Multivariate OLS Regression with Interaction Term
model_formula = (
    'roi_pct ~ budget_m_usd + critic_score + dir_avg_roi +'
    ' critic_score:dir_avg_roi'
)
model = smf.ols(formula=model_formula, data=df).fit()
print('--- OLS REGRESSION RESULTS ---')
print(model.summary())

# 4. Strategic Performance Quadrant Segmentation
median_dir_roi = df['dir_avg_roi'].median()
median_critic = df['critic_score'].median()


def classify_segment(row):
  high_dir = row['dir_avg_roi'] >= median_dir_roi
  high_critic = row['critic_score'] >= median_critic
  if high_dir and high_critic:
    return 'Auteur Success (High Talent + High RT)'
  elif high_dir and not high_critic:
    return 'Commercial Heavyweight / Critic-Proof (High Talent + Low RT)'
  elif not high_dir and high_critic:
    return 'Dark Horse Breakout (Low Talent + High RT)'
  else:
    return 'Underperforming / Flop Risk (Low Talent + Low RT)'


df['performance_segment'] = df.apply(classify_segment, axis=1)

# 5. Export segmented dataset safely to data folder
df.to_csv(output_path, index=False)
print(f'\nSaved segmented dataset successfully to: {output_path}')