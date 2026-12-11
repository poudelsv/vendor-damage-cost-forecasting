-- Damage cost breakdown: parts vs labour vs downtime, by damage type.
-- Added 2026-12-11: shows whether a damage type is expensive because of
-- parts, labour, or aircraft downtime.
SELECT i.damage_type,
  ROUND(SUM(d.parts_usd), 2) AS parts_cost,
  ROUND(SUM(d.labour_usd), 2) AS labour_cost,
  ROUND(SUM(d.downtime_usd), 2) AS downtime_cost,
  ROUND(SUM(d.total_usd), 2) AS total_cost
FROM incidents i
JOIN damage_costs d ON d.incident_id = i.incident_id
GROUP BY i.damage_type
ORDER BY total_cost DESC;
