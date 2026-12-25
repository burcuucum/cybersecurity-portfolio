# ISO 27001 risk and audit exercise

Can a fictional packaging site demonstrate that its controls work? I used Python to check sample records and Excel to compare the risks, proposed treatments and evidence.

I found that one sample restore exceeded its target by 96 minutes. Another finished on time but lacked an integrity check. [Review the evidence and decisions](../../assurance/README.md).

![Current and projected counts for twelve exercise risks](../../assurance/iso27001-risk.svg)

Each cell counts risks with the same likelihood and impact. Target ratings are estimates.

![Risk bands and working control coverage](evidence/results.png)

Of the 12 risks, four were rated critical and seven high. Six checks raised nine exceptions. The projected ratings leave two high risks. The working Statement of Applicability (SoA) records initial reasoning for 23 entries. The original 70 undecided entries remain in the baseline for comparison. My [follow-up review](review/README.md) now covers all 93 references. I propose including 92 and have left outsourced development open. No decision has formal approval.

## Current review

[Statement of Applicability](review/soa.md) · [Control gaps](review/gaps.md) · [Risk treatment plan](review/treatment.md) · [Scenario assumptions](review/scope-decisions.md)

## Baseline documents
- [Editable ISMS audit workbook](ISMS-Audit-Workbook.xlsx), including dashboard, risk register, actions, SoA, audit exceptions and assets.
- [Scope and stakeholders](reports/isms-scope.md) · [Risk method and acceptance](reports/risk-method.md) · [Clause-level gap assessment](reports/gap-assessment.md)
- [Risk register](data/risks.csv) · [Initial treatment register](data/treatments.csv) · [Initial SoA](data/soa-working-register.csv)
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
