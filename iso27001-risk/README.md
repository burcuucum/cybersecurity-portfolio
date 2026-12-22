# Information security risk assessment

**[Open the expanded case study with new evidence and deliverables](case-study/README.md)**

## Case study at a glance

**Objective:** Build a traceable risk assessment and treatment package for a fictional UK manufacturer.

**Tools and skills:** ISO/IEC 27001:2022 context · Excel · CSV registers · Python validation

**Outcome:** 6 assets, 6 risks and 6 treatment actions validated; highest inherent risks 20/25.

![Iso27001 Risk — results from the offline exercise](evidence/results-dashboard.png)

*The dashboard reflects the risk register and validation output. The workbook is editable and includes a formula-based risk matrix.*

[View the actual local execution log](evidence/execution.txt)

## Investigation and assessment approach

Define the scope, catalogue assets, rate likelihood and impact, propose residual targets and map each risk to an owner, treatment action and evidence of implementation.

[Download Excel risk assessment](ISO27001-Risk-Assessment.xlsx) · [Risk register CSV](risk-register.csv) · [Risk matrix preview](evidence/risk-matrix.png) · [Risk register preview](evidence/risk-register-preview.png)

## Project details

A fictional UK manufacturer with 100 employees needs a starting ISMS scope and a practical view of information security risk. The scope is its office IT, production-support applications, backups and supplier access. Production safety systems require a separate specialist assessment.

The exercise uses a five-by-five risk matrix: likelihood 1 (rare) to 5 (almost certain) and impact 1 (minor) to 5 (severe). Score = likelihood × impact; 1–4 low, 5–9 medium, 10–15 high, 16–25 critical. The thresholds are a local example, not ISO requirements.

## Deliverables

- [Asset inventory](asset-inventory.csv): systems, owner and criticality.
- [Risk register](risk-register.csv): inherent and target residual scores with named role owners.
- [Treatment plan](treatment-plan.csv): actions, evidence and acceptance criteria.
- [Selected control applicability review](control-applicability.csv): rationale and implementation gaps.
- [Gap review](gap-review.md) and [policy excerpt](policy.md).

Run `python validate.py` to verify the risk calculations and asset links. It is a tabletop design exercise, not a certified or implemented ISMS. The control review is illustrative and deliberately not a complete Statement of Applicability or audit of ISO/IEC 27001.

Reference: [ISO/IEC 27001:2022](https://www.iso.org/standard/27001).

## Excel workbook preview

The workbook contains five sheets: risk register, risk matrix, assets, treatment plan and control review. Yellow input cells allow likelihood and impact scores to be changed; the inherent and target scores recalculate.

![Rendered risk matrix from the Excel workbook](evidence/risk-matrix.png)

[Download the editable workbook](ISO27001-Risk-Assessment.xlsx)
