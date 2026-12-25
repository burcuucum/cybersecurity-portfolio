# Which risks would I keep open?

Northfield Foods is a fictional UK packaging site. I reviewed its [business IT and production support services](../reports/isms-scope.md). My first priority would be to check the supplier account that remained active 12 days after expiry. It had MFA, so a check for missing MFA alone would have missed it.

[Draft SoA and evidence requests](soa.md) · [Treatment plan and residual risks](treatment.md) · [Nine sample exceptions](../reports/audit-findings.csv)

## Scope decisions

I started with 23 decisions in the [baseline workbook](../ISMS-Audit-Workbook.xlsx). The first review added 63. I then used [four explicit assumptions](scope-decisions.md) to revisit the remaining seven. Six now have a reason for inclusion. I kept outsourced development open because buying ERP support does not establish that the supplier writes code.

**92 proposed inclusions · 1 open decision · 0 approved exclusions**

[See all 93 gaps and proposed actions](gaps.md). The original ratings comprise seven gaps, eight partial controls, two designs with incomplete evidence, six unverified controls and 70 unassessed controls. The new assumptions change scope only. They provide no evidence of implementation.

## Gap assessment

| Sample and control references | What I found | What would change my decision |
|---|---|---|
| U02 · A.8.2, A.8.5 | No MFA and 110 days since review against a 90-day limit. Two findings concern one account. | Check current enrolment and a dated approval separately. |
| U04 · A.5.22 | Supplier access continued beyond expiry. | Test whether an expired entitlement still grants access in the next authorised review. |
| BK01 · A.5.30, A.8.13 | Recovery took 5 h 36 min against four hours. | Repeat with the same volume of data. Check timing and integrity. |
| BK03 · A.8.13 | The restore was quick enough but integrity was unverified. | Reconcile restored batches with the quality register before release. |
| P01 · A.8.8 | The ticket was ten days overdue with no approved exception. | Require closure evidence. An exception would leave exposure to reassess. |
| L01, L03 · A.8.15 | L01 retained 30 of 90 days. L03 retained 92 days but retrieval was untested. | Retrieve a dated record from each archive at the required age. |
| TR03 · A.6.3 | One required training record was incomplete. | Check completion after the reminder. Assignment alone leaves the gap open. |

## Risk after treatment

![Risk counts by likelihood and impact before and after proposed measures](../../../assurance/iso27001-risk.svg)

The right-hand estimates assume that the actions work. R01 and R05 would still score 10 because the potential impact remains severe. I would ask leadership to consider tighter access limits before accepting either exposure. For R03, a faster restore could limit downtime. Until a repeat test shows that improvement, I would keep the current score of 20.

I would also challenge the proposed reduction in impact for R08. Longer retention helps an investigation. It cannot by itself show that an incident causes less harm. Keeping impact at four and using the proposed likelihood of two gives eight instead of six. This sensitivity check leaves the original target unchanged.

## Reproduce the review

Run `python3 build.py` in this directory. It combines [my scope notes](decisions.txt) and [review questions](checks.txt) with the original fictional registers, checks the identifiers and scores, then rebuilds the SoA, gap assessment and treatment plan. The three fields in each note are the primary risk number, rationale and requested evidence. A question mark marks an open decision. Owners are proposals based on risk ownership with role-specific overrides. The script checks consistency. It cannot decide applicability.

## Sources and limits

I used the [ISO overview](https://www.iso.org/standard/27001) for context and a [public control index](https://docs.etershield.com/en/conformidade/controlos-iso-iec-27001-2022-annex-a.html) to check numbering. [NIST SP 800-30](https://csrc.nist.gov/pubs/sp/800/30/r1/final) informed the risk discussion and [NIST SP 800-53A](https://csrc.nist.gov/pubs/sp/800/53/a/r5/final) informed the evidence questions. The ratings and deadlines belong to this exercise. I did not consult the licensed text or assess conformity. An independent reviewer would need to verify the requirements, evidence and decisions before relying on this draft.
