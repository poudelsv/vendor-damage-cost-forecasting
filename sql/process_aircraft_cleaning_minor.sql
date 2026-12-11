-- Aircraft Cleaning (Minor): incidents by damage type.
-- Added 2026-12-11.
SELECT damage_type, COUNT(*) AS incidents,
  ROUND(AVG(damage_cost_usd), 2) AS avg_cost,
  ROUND(SUM(damage_cost_usd), 2) AS total_cost
FROM incidents
WHERE process = 'Aircraft Cleaning' AND severity = 'Minor'
GROUP BY damage_type
ORDER BY total_cost DESC;
