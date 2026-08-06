-- =====================================================================
-- Hollywood ROI & Critical Consensus Matrix — Analytical SQL
-- Compatible with SQLite, DuckDB, PostgreSQL, and Snowflake
-- =====================================================================

-- 1. Top 25 ROI films with strong critical consensus (score >= 80)
SELECT
    title,
    genre,
    release_year,
    budget_m_usd,
    worldwide_gross_m_usd,
    critic_score,
    audience_score,
    roi_pct
FROM movies
WHERE critic_score >= 80
ORDER BY roi_pct DESC
LIMIT 25;

-- 2. Performance Summary by Genre & Budget Tier
SELECT
    genre,
    budget_tier,
    COUNT(*) AS film_count,
    ROUND(AVG(critic_score), 2) AS avg_critic_score,
    ROUND(AVG(audience_score), 2) AS avg_audience_score,
    ROUND(AVG(budget_m_usd), 2) AS avg_budget_m,
    ROUND(AVG(worldwide_gross_m_usd), 2) AS avg_gross_m,
    ROUND(AVG(roi_pct), 2) AS avg_roi_pct
FROM movies
GROUP BY genre, budget_tier
ORDER BY avg_roi_pct DESC;

-- 3. Director Leaderboard (Directors with 5+ films, ranked by average ROI)
SELECT
    director,
    COUNT(*) AS films_directed,
    ROUND(AVG(critic_score), 2) AS avg_critic_score,
    ROUND(AVG(roi_pct), 2) AS avg_avg_roi_pct,
    ROUND(SUM(profit_m_usd), 2) AS total_profit_m
FROM movies
GROUP BY director
HAVING COUNT(*) >= 5
ORDER BY avg_avg_roi_pct DESC
LIMIT 20;

-- 4. Critic vs. Audience Divergence (Highest Critic Score minus Audience Score gaps)
SELECT
    title,
    genre,
    director,
    critic_score,
    audience_score,
    (critic_score - audience_score) AS critic_audience_gap,
    roi_pct
FROM movies
WHERE critic_score >= 75 AND audience_score <= 60
ORDER BY critic_audience_gap DESC
LIMIT 15;

-- 5. Studio Type Profitability Breakdown
SELECT
    studio_type,
    COUNT(*) AS total_films,
    ROUND(AVG(budget_m_usd), 2) AS mean_budget_m,
    ROUND(AVG(worldwide_gross_m_usd), 2) AS mean_gross_m,
    ROUND(AVG(roi_pct), 2) AS mean_roi_pct,
    ROUND(SUM(CASE WHEN profit_m_usd > 0 THEN 1 ELSE 0.0 END) / COUNT(*) * 100, 2) AS pct_profitable
FROM movies
GROUP BY studio_type
ORDER BY mean_roi_pct DESC;