# 🎬 The Hollywood ROI & Critical Consensus Matrix
*An End-to-End Data Science Portfolio Project Decoding Financial Returns, Star Power, Critical Consensus, and Budget Dependencies in Theatrical Film.*

---

## 📊 Data Source & Acknowledgments
The underlying quantitative analysis is powered by the **TMDB 5000 Movie Dataset**, sourced via Kaggle and The Movie Database (TMDb) API. This dataset provides comprehensive historical metadata on production budgets, worldwide box office grosses, primary genres, release dates, director track records, top-billed star casts, and audience/critic review ratings.

---

## 🚀 Executive Summary & Project Goal
In the film industry, greenlighting a movie is a high-stakes financial gamble. This project moves beyond guesswork by analyzing **895 established theatrical feature films** (mature director track records) released from 1990 onward. 

Designed as a strategic decision-making engine for **studio executives, producers, and financial risk analysts**, this repository models what truly drives financial returns and safe capital investment.

---

## ⚖️ Financial Context: ROI Is Not Artistic Quality
A critical distinction in this analysis is that **ROI does not measure artistic greatness or cultural prestige; it measures capital efficiency and downside risk mitigation.** * **The "Safe Bet" (High ROI, Low Capital Exposure):** Low-budget releases can achieve staggering percentage returns (300%–500%+ ROI) because their break-even threshold is minimal. For a studio, these act as portfolio hedges—low downside risk with asymmetric upside.
* **The "High-Stakes Tentpole" (Moderate ROI, Massive Capital Exposure):** Franchise blockbusters require massive production and marketing overhead ($150M+). Even pulling in hundreds of millions globally results in a more compressed percentage ROI because the scale of capital required demands an enormous box office just to clear break-even.

---

## 🔍 What Specifically Drives High ROI? (Star Power vs. RT Score vs. Budget)
A core debate in Hollywood is whether financial success is fueled by actor star power, critical acclaim, or scale. Our multivariate regression ($R^2 = 0.478$) reveals that **ROI drivers are entirely budget-dependent**:

1. **Low-Budget Films (<$25M era-adjusted): Asymmetric Upside Driven by Critical Consensus**
   * *The Dynamic:* Because their break-even point is low, big-name actor star power is rarely required. Instead, a strong Rotten Tomatoes critical score ($\ge 75$) acts as the primary organic marketing engine, unlocking exponential percentage returns.
   * *Driver:* **Controlled capital exposure paired with high critical consensus.**

2. **Blockbusters ($85M+): Capital Dilution & Pre-Existing IP**
   * *The Dynamic:* The regression proves an inverse relationship between budget size and percentage ROI ($\beta = -0.52, p = 0.001$). Massive capital scale dilutes percentage returns.
   * *Driver:* These films rely on big-name stars and pre-existing franchise IP to guarantee massive opening weekends. While they can survive low critical scores ("Critic-Proof" heavyweights) and post positive gross profits, achieving *astronomical* percentage ROI is mathematically rare due to high capital overhead.

3. **Mid-Budget Films ($25M–$85M): The Equilibrium Sweet Range**
   * *The Dynamic:* Suffer from compressed profit margins if they lack strong genre execution or word-of-mouth momentum, as their overhead is too high to be rescued by niche audiences alone.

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