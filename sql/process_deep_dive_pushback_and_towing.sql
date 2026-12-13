-- Deep dive: Pushback & Towing incidents by damage type and severity.
-- Added 2026-12-13: Pushback & Towing is one of the higher-exposure processes, so this
-- breaks its cost down to see whether one damage type drives it.
SELECT damage_type, severity, COUNT(*) AS incidents,
  ROUND(AVG(damage_cost_usd), 2) AS avg_cost,
  ROUND(SUM(damage_cost_usd), 2) AS total_cost
FROM incidents
WHERE process = 'Pushback & Towing'
GROUP BY damage_type, severity
ORDER BY total_cost DESC;
