-- Monthly damage exposure trend with 3-month rolling average.
-- Added 2026-12-11: the raw monthly series is noisy, so the rolling average
-- is what goes into the stakeholder summary.
SELECT substr(incident_date, 1, 7) AS month,
  COUNT(*) AS incidents,
  ROUND(SUM(damage_cost_usd), 2) AS total_cost,
  ROUND(AVG(SUM(damage_cost_usd)) OVER (
    ORDER BY substr(incident_date, 1, 7)
    ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS rolling_3mo_avg_cost
FROM incidents
GROUP BY month
ORDER BY month;
