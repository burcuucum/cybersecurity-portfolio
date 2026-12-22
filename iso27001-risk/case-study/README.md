# ISMS implementation planning and internal audit exercise

A fictional one-site UK food packager needs a repeatable security risk process and a way to challenge control effectiveness. The first priority is not certification: it is obtaining reliable evidence of identity reviews, vendor expiry, restore capability and patch performance.

![Risk bands and working control coverage](evidence/results.png)

**Result:** 12 assets and risks assessed; 4 critical and 7 high current estimates. Nine exceptions were identified by running six defined sample checks. The target register would leave two high risks; no target score is achieved or accepted. The SoA working register has 93 identifier slots, of which 23 have an initial applicability rationale and 70 remain undecided. It is **not** a completed or approved Statement of Applicability.

## Working documents
- [Editable ISMS audit workbook](ISMS-Audit-Workbook.xlsx), including dashboard, risk register, actions, SoA, audit exceptions and assets.
- [Scope and stakeholders](reports/isms-scope.md) · [Risk method and acceptance](reports/risk-method.md) · [Clause-level gap assessment](reports/gap-assessment.md)
- [Risk register](data/risks.csv) · [Treatment register](data/treatments.csv) · [Working SoA](data/soa-working-register.csv)
- [Audit programme and criteria](reports/audit-programme.md) · [Findings and proposed corrective actions](reports/audit-findings.csv) · [Corrective action plan](reports/corrective-action-plan.csv) · [Risk acceptance log](reports/risk-acceptance-register.csv) · [Management review briefing](reports/management-review.md)

![Actual workbook rendering: summary](evidence/screenshots/dashboard.png)

[Audit findings workbook view](evidence/screenshots/audit-findings.png) · [Working SoA view](evidence/screenshots/soa.png)

## Reproduce and investigate

From this directory, Python 3.10+:

```sh
python scripts/audit_exercise.py
python -m unittest discover -s tests -v
```

Read [the execution transcript](evidence/execution.txt), [generated summary and evidence hashes](reports/assessment-summary.json), and the [scenario inputs](data/README.md). Input files are deliberately designed to include exceptions. The script evaluates criteria and checks risk/asset/treatment/control references; it does not validate legal compliance or controls operating in a real organisation.

Example: U02 fails two privileged-access criteria; U04 is an active expired vendor identity; BK03 lacks verified integrity. Record each separately, assign an owner and ask for fresh evidence. The test findings are observations in this fictional case only. Before genuine audit sign-off, obtain the licensed standard, complete the SoA, verify actual evidence, confirm independence, and capture risk acceptance and leadership decisions.

## References
[ISO/IEC 27001:2022](https://www.iso.org/standard/27001) and [Amd 1:2024](https://www.iso.org/standard/88435.html). Control wording and thresholds are original working notes, not the licensed standard. See also the [earlier foundation exercise](../README.md).
