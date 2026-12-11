-- Vendor watchlist: vendors with repeat operational issues and
-- above-baseline incident counts. Added 2026-12-11: this is the list that
-- feeds the monthly vendor review, not the full scorecard.
SELECT a.vendor_id, a.process,
  COUNT(*) AS discrepant_audits,
  SUM(CASE WHEN a.repeat_operational_issue = 'Yes' THEN 1 ELSE 0 END) AS repeat_issues,
  ROUND(SUM(i.damage_cost_usd), 2) AS total_damage_cost
FROM audits a
JOIN incidents i ON i.vendor_id = a.vendor_id AND i.process = a.process
WHERE a.discrepancy_type <> 'match'
GROUP BY a.vendor_id, a.process
HAVING repeat_issues > 0
ORDER BY total_damage_cost DESC;
