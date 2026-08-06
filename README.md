# 🎬 The Hollywood ROI & Critical Consensus Matrix
*An End-to-End Data Science Portfolio Project Decoding Financial Returns, Star Power, Critical Consensus, and Budget Dependencies in Theatrical Film.*

---

## 🚀 Executive Summary & Project Goal
In the film industry, greenlighting a movie is a high-stakes financial gamble. This project moves beyond guesswork by analyzing **895 established theatrical feature films** (mature director track records) released from 1990 onward. 

Designed as a strategic decision-making engine for **studio executives, producers, and marketing directors**, this repository models what truly drives financial returns and safe capital investment.

---

## 🔍 The Core Analytical Question: What Drives High ROI?
A central debate in Hollywood is whether financial success is fueled by **actor star power**, **Rotten Tomatoes critical scores**, or if it fundamentally depends on the **film's budget tier**. 

Our multivariate regression and segmentation analysis ($R^2 = 0.478$) reveals that **ROI drivers are entirely budget-dependent**:

1. **Low-Budget Films (<$25M era-adjusted): Asymmetric Upside Driven by Critical Consensus**
   * *The Dynamic:* Low-budget films exhibit wide ROI variance. Because their break-even threshold is minimal, star power is rarely required. Instead, a strong Rotten Tomatoes critical score ($\ge 75$) acts as the primary organic marketing engine, unlocking exponential, outsized returns (300%–500%+ ROI).
   * *Takeaway:* High ROI in this tier is a function of **controlled capital exposure paired with high critical consensus**.

2. **Blockbusters ($85M+): Capital Dilution & Pre-Existing IP**
   * *The Dynamic:* The regression proves an inverse relationship between budget size and percentage ROI ($\beta = -0.52, p = 0.001$). Massive production and marketing overhead dilutes percentage returns. 
   * *The Role of Actors/Director:* Blockbusters rely heavily on big-name stars and pre-existing franchise IP to guarantee massive opening weekends. While they can survive low critical scores ("Critic-Proof" commercial heavyweights) and still post positive gross returns (mean 335% ROI), achieving *astronomical* percentage ROI is mathematically rare due to high capital scale.

3. **Mid-Budget Films ($25M–$85M): The Equilibrium Sweet Spot**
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