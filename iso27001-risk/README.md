# Information security risk assessment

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
