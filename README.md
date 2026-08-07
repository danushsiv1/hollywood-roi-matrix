# 🎬 The Hollywood ROI & Critical Consensus Matrix
*An End-to-End Data Science Portfolio Project Decoding Financial Returns, Star Power, Critical Consensus, and Budget Dependencies in Theatrical Film.*

---

## 📊 Data Source & Acknowledgments
The underlying quantitative analysis is powered by the **TMDB 5000 Movie Dataset**, sourced via Kaggle and The Movie Database (TMDb) API. This dataset provides comprehensive historical metadata on production budgets, worldwide box office grosses, primary genres, release dates, director track records, top-billed star casts, content/TV ratings, and audience/critic review ratings.

---

## 🚀 Executive Summary & Project Goal
In the film industry, greenlighting a movie is a high-stakes financial gamble. This project moves beyond guesswork by analyzing **895 established theatrical feature films** (mature director track records) released from 1990 onward. 

Designed as a strategic decision-making engine for **studio executives, producers, and financial risk analysts**, this repository models what truly drives financial returns and safe capital investment.

---

## ⚖️ Financial Context: ROI Is Not Artistic Quality
A critical distinction in this analysis is that **ROI does not measure artistic greatness or cultural prestige; it measures capital efficiency and downside risk mitigation.**

* **The "Safe Bet" (High ROI, Low Capital Exposure):** Low-budget releases can achieve staggering percentage returns (300%–500%+ ROI) because their break-even threshold is minimal. For a studio, these act as portfolio hedges—low downside risk with asymmetric upside.
* **The "High-Stakes Tentpole" (Moderate ROI, Massive Capital Exposure):** Franchise blockbusters require massive production and marketing overhead ($150M+). Even pulling in hundreds of millions globally results in a more compressed percentage ROI because the scale of capital required demands an enormous box office just to clear break-even.

---

## 🔍 What Specifically Drives a Movie's Profitability?
Our multivariate regression ($R^2 = 0.478$) and feature segmentation framework demonstrate that film profitability is not driven by a single magic bullet, but by a precise interaction of **Genre**, **MPAA/TV Ratings**, **Director Track Record**, and **Rotten Tomatoes Score** mapped against the **Budget Tier**:

1. **Genre Dynamics & Capital Scaling**
   * *Horror & Thrillers:* Exhibit the highest baseline ROI across the industry due to minimal production overhead and evergreen audience demand.
   * *Sci-Fi & Action Blockbusters:* Drive massive gross box office dollars, but require high capital expenditures that compress percentage ROI.

2. **MPAA / Content Ratings (Audience Reach)**
   * *PG-13:* Statistically yields the highest average commercial scaling because it captures the broadest multi-generational demographic (families, teens, and adults combined).
   * *R-Rated Films:* Can achieve high profitability when budgets are tightly controlled, but carry a built-in demographic ceiling.

3. **Director Track Record (Risk Mitigation)**
   * Filtering for directors with 3+ established theatrical films reveals a **"Director Floor"**—experienced directors significantly lower the probability of catastrophic financial failure and control production overruns.

4. **Rotten Tomatoes Score (The Critical Multiplier)**
   * *Low-Budget Films (<$25M):* A high Rotten Tomatoes score ($\ge 75$) acts as the primary organic marketing engine, replacing multi-million-dollar ad spends with word-of-mouth momentum to unlock exponential returns.
   * *High-Budget Tentpoles ($85M+):* Less dependent on critical consensus for opening weekend (which relies on pre-existing IP and star power), but vulnerable to sharp second-week box office drops if critically panned.

---

## 💻 How to Use and Run the Project in the Terminal

You can execute, test, and query the entire data science pipeline directly from your command line:

### 1. Install Dependencies
Ensure your Python environment is set up with required packages:
```bash
pip install -r requirements.txt
```

### 2. Run the Analytics & Regression Pipeline
Execute the modeling script to process data and output figures:
```bash
python src/talent_consensus_segmentation.py
```

### 3. Query the Local SQLite Database
Inspect financial performance and director leaderboards interactively via SQLite:
```bash
sqlite3 data/hollywood_roi.db
```
*Example SQL query inside the SQLite prompt:*
```sql
SELECT title, genre, budget_m_usd, roi_pct 
FROM movies 
ORDER BY roi_pct DESC 
LIMIT 5;
```
*(Type `.exit` to leave the SQLite prompt).*

---

## 🛠️ Technical Architecture & Repository Structure

```text
hollywood-roi-matrix/
│
├── data/
│   ├── movies.csv                   # Master dataset of 895 established feature films
│   ├── movies_tableau.csv           # Cleaned export optimized for Tableau BI
│   ├── movies_segmented.csv         # Includes regression quadrants & director metrics
│   ├── director_leaderboard.csv     # Filtered director track records (3+ films)
│   └── genre_decade_kpis.csv        # Granular genre, decade & budget tier benchmarks
│
├── src/
│   ├── database_setup.py            # Local SQLite loader & automated query verifier
│   └── talent_consensus_segmentation.py # OLS regression & quadrant classification pipeline
│
├── sql/
│   └── queries.sql                  # Analytical SQL queries (SQLite / PostgreSQL compatible)
│
├── outputs/
│   └── figures/                     # Saved Seaborn & Matplotlib regression charts
│
├── requirements.txt                 # Dependencies (pandas, numpy, statsmodels, sqlite3)
└── README.md                        # Executive project documentation
```

---
*Built with Python (Pandas, Statsmodels, Seaborn), SQL, and Tableau.*