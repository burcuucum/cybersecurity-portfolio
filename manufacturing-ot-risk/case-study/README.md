# OT cyber risk and business continuity: food packaging case

This fictional site depends on packaging controls, HMI visibility, batch scheduling, supplier maintenance and quality traceability. The assessment uses risk-based zones and conduits to connect technical decisions to production continuity and safe recovery. It uses no employer information.

![Risk and downtime exercise results](evidence/results.png)

**Outcome:** 10 in-scope assets, 7 conceptual zones (including separate safety governance), 6 proposed conduits, 10 risk scenarios and 6 BIA service objectives. Two current risks are critical: ransomware movement through a boundary and compromised supplier access. The tabletop decision logic stays on hold at three injects and permits only a proposed restart at the final fictional gate. No physical restart or plant test was performed.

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
