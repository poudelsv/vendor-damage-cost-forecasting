-- Baggage Handling (Severe): incidents by damage type.
-- Added 2026-12-13.
SELECT damage_type, COUNT(*) AS incidents,
  ROUND(AVG(damage_cost_usd), 2) AS avg_cost,
  ROUND(SUM(damage_cost_usd), 2) AS total_cost
FROM incidents
WHERE process = 'Baggage Handling' AND severity = 'Severe'
GROUP BY damage_type
ORDER BY total_cost DESC;
