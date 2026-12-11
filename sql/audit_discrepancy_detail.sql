-- Audit discrepancies by type and process, with vendor counts.
-- Added 2026-12-11: separates reporting gaps (vendor under-reports) from
-- operational repeats so the follow-up goes to the right team.
SELECT discrepancy_type, process,
  COUNT(*) AS audits,
  COUNT(DISTINCT vendor_id) AS vendors_affected,
  SUM(CASE WHEN repeat_operational_issue = 'Yes' THEN 1 ELSE 0 END) AS repeat_issues
FROM audits
WHERE discrepancy_type <> 'match'
GROUP BY discrepancy_type, process
ORDER BY audits DESC;
