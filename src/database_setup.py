import os
import sqlite3
import pandas as pd

# Get the directory where this script is located (src/)
script_dir = os.path.dirname(os.path.abspath(__file__))
# Navigate up one level to project root, then into data/ and databases/
project_root = os.path.dirname(script_dir)

db_path = os.path.join(project_root, 'hollywood_roi.db')
csv_path = os.path.join(project_root, 'data', 'movies.csv')

# 1. Connect to local SQLite database
conn = sqlite3.connect(db_path)

# 2. Check and load master movies dataset into SQL table
if os.path.exists(csv_path):
  df_movies = pd.read_csv(csv_path)
  df_movies.to_sql('movies', conn, if_exists='replace', index=False)
  print(f'Successfully loaded {len(df_movies)} rows into SQLite table "movies".')
else:
  print(f'Error: Could not find "movies.csv" at: {csv_path}')
  conn.close()
  exit()

# 3. Test Analytical SQL Queries
print('\n--- RUNNING SQL VERIFICATION: TOP 5 ESTABLISHED DIRECTORS BY ROI ---')
query_director_leaderboard = """
SELECT 
    director,
    COUNT(*) AS film_count,
    ROUND(AVG(critic_score), 2) AS avg_critic_score,
    ROUND(AVG(roi_pct), 2) AS avg_roi_pct,
    ROUND(SUM(profit_m_usd), 2) AS total_profit_m
FROM movies
GROUP BY director
HAVING COUNT(*) >= 3
ORDER BY avg_roi_pct DESC
LIMIT 5;
"""
df_res1 = pd.read_sql_query(query_director_leaderboard, conn)
print(df_res1.to_string(index=False))

conn.close()
print('\nDatabase setup and query verification complete!')