# Recovery planning for a food packaging line

I used Python and Excel to trace the dependencies between six services and compare their recovery targets. The exercise considers when a restart decision would need more evidence.

The controller baseline has a two-hour recovery target, but the store it depends on has four hours. [See the recovery sequence and test assumptions](../../assurance/README.md).

![Current and projected counts for ten OT scenarios](../../assurance/manufacturing-ot-risk.svg)

Darker cells contain more risks. The right panel models the proposed actions. No industrial equipment was tested.

![Risk and downtime exercise results](evidence/results.png)

I mapped ten assets to seven proposed zones and reviewed six connections. Two risks scored as critical in this scenario, one involving ransomware crossing a boundary and one involving supplier access. The first three tabletop decisions kept production on hold. The final decision was a proposed restart only.

## Review

- [Editable OT risk and continuity workbook](OT-Risk-and-Continuity.xlsx): risk register, linked risk summary, BIA, downtime model, roadmap, assets, zones, and conduits.
- [Architecture and Purdue-style hierarchy](reports/architecture.md) · [Conduits](data/conduits.csv) · [Zone register](data/zones.csv).
- [Risk register](data/risks.csv) · [Recovery priorities and BIA](reports/business-continuity.md) · [BIA inputs](data/bia.csv) · [Remediation roadmap](data/roadmap.csv)
- [Vendor access exercise](data/vendor-access-sample.csv) · [Tabletop injects](data/tabletop-decisions.csv) · [Management brief](reports/management-brief.md)

![Actual workbook rendering: recovery and risk summary](evidence/screenshots/dashboard.png)

[Downtime calculator](evidence/screenshots/downtime.png) · [BIA objectives](evidence/screenshots/bia.png)

## Reproduce
```sh
python scripts/assess_ot.py
python -m unittest discover -s tests -v
```
[Execution transcript](evidence/execution.txt) and [machine-readable results with input hashes](reports/exercise-results.json).

The eight-hour scenario is £2,880 of lost gross contribution, excluding catch-up, scrap and recovery costs. Editable inputs can model alternatives. RTO and RPO are assumed objectives, not proven recovery capability. An open supplier request during the exercise is evidence to request, not a real breach. The project applies the public concepts of ISA/IEC 62443-3-2 and NIST SP 800-82 Rev. 3; target security levels and formal control requirements need a licensed specialist review. Never test live safety or process-control systems without authorisation.

See the [earlier foundation exercise](../README.md).
