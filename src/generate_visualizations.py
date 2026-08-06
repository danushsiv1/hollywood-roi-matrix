import os
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# 1. Resolve paths safely
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)

csv_path = os.path.join(project_root, 'data', 'movies.csv')
output_dir = os.path.join(project_root, 'outputs', 'figures')

# Ensure output directory exists
os.makedirs(output_dir, exist_ok=True)

if not os.path.exists(csv_path):
  raise FileNotFoundError(f'Could not find movies.csv at: {csv_path}')

# 2. Load dataset
df = pd.read_csv(csv_path)

# 3. Generate Visualizations
sns.set_theme(style='whitegrid')

# Chart 1: Budget vs ROI Distribution
plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=df,
    x='budget_m_usd',
    y='roi_pct',
    hue='budget_tier',
    palette='muted',
    alpha=0.7,
)
plt.title(
    'Hollywood Asymmetric Upside: Production Budget vs. Percentage ROI',
    fontsize=12,
    fontweight='bold',
)
plt.xlabel('Production Budget ($M USD)', fontsize=10)
plt.ylabel('Return on Investment (ROI %)', fontsize=10)
plt.tight_layout()

chart_path = os.path.join(output_dir, 'budget_vs_roi.png')
plt.savefig(chart_path, dpi=300)
plt.close()

print(f'Successfully generated and saved chart to: {chart_path}')