# Preventable exposure: how the number is built

Date: 2026-12-11

Preventable exposure is the excess cost above a 2-per-month baseline
(12 incidents over the 6-month sample) in vendor+process groups that
recur, at a 25% achievable-reduction assumption. Only groups with 13+
incidents count; the excess incidents are priced at the group's average
damage cost and multiplied by 0.25.

Worked example from the current sample: 142 incidents,
$73,903.00 total damage, preventable exposure $8,944.98. The
25% figure is an assumption to be revisited with stakeholders, not a
measured saving — the README says so, and this note exists so the next
person can see exactly where the number came from.

All inputs are SYNTHETIC sample data, not Delta records.
