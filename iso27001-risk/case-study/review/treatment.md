# Treatment and residual risk review

All actions are proposed. Days run from approval of the plan. No residual score has been verified or accepted. [Scoring method](../reports/risk-method.md) · [Original exceptions](../reports/audit-findings.csv)

## Additional work under the revised assumptions

The [control actions](gaps.md) use the same treatment IDs. The original deadlines below apply to the original actions. The following checks have separate proposed deadlines from approval. No test has been performed.

| Plan | Owner and timing | Evidence needed before reassessment |
|---|---|---|
| T12 · S1 | Procurement lead, 30 days | Export a sample mailbox, verify readability and obtain the provider’s exit terms. Review the effect on email continuity. |
| T04 and T06 · S2 | HR and IT managers, 14 days | Match the laptop to the loan record and demonstrate an authorised payroll session using dummy data. Check that local copies are dealt with under the agreed policy. |
| T07 · S3 | IT manager, 21 days | Review repository access, reject a malformed order and reconcile the count and totals for a valid batch. Finance should witness a rollback test. |
| T12 · S4 | Procurement lead, 30 days | Establish whether a supplier writes code. Record the scope decision and request development assurance if applicable. Keep A.8.30 open pending evidence. |

The original scores are retained for comparison. Reassess exposure with the owners after checking the assumptions. Do not reduce a score on the strength of a planned action.

## R05 · Stale vendor access enables unauthorised support session

**Engineering manager · T05 · within 7 days**

Inherent 4 × 5 = 20 (critical) → current 4 × 5 = 20 (critical) → projected residual 2 × 5 = 10 (high).

Basis — Sampled expired account remains active.

Related control actions — A.5.19, A.5.22, A.6.6, A.8.20, A.8.21, A.8.22.

- F03 (U04) — Expired vendor account remains active

- Proposed action — Disable expired vendor identity, then time-box and supervise access.
- Evidence — Approval and disablement record.
- Verification — Expired accounts disabled and current access approved.
- Decision — Escalate for further treatment or a time-limited leadership decision.

## R01 · Unreviewed privileged account permits account misuse

**IT manager · T01 · within 14 days**

Inherent 4 × 5 = 20 (critical) → current 4 × 5 = 20 (critical) → projected residual 2 × 5 = 10 (high).

Basis — No recent review; sampled privileged MFA gap.

Related control actions — A.5.1, A.5.2, A.5.9, A.5.15, A.5.16, A.5.17, A.5.36, A.6.5, A.8.2, A.8.5, A.8.18.

- F01 (U02) — Active privileged account has no MFA
- F02 (U02) — Privileged review exceeds 90-day criterion

- Proposed action — Review privileges and remove exceptions, then enforce MFA.
- Evidence — Account review and MFA export.
- Verification — All sampled privileged IDs have MFA and approved review.
- Decision — Escalate for further treatment or a time-limited leadership decision.

## R06 · Outdated endpoint package exposes staff device

**IT manager · T06 · within 14 days**

Inherent 4 × 4 = 16 (critical) → current 4 × 4 = 16 (critical) → projected residual 2 × 4 = 8 (medium).

Basis — One sampled high-priority finding overdue.

Related control actions — A.5.6, A.5.7, A.5.10, A.7.9, A.7.14, A.8.1, A.8.7, A.8.8, A.8.9, A.8.19.

- F06 (P01) — Overdue P1 finding without approved exception

- Proposed action — Resolve overdue finding or document time-limited exception.
- Evidence — Ticket and comparable rescan.
- Verification — Priority finding closed with evidence or accepted exception.
- Decision — Request owner and ISMS lead review after verification.

## R03 · Unsuccessful restore exceeds recovery objective

**Infrastructure lead · T03 · within 21 days**

Inherent 4 × 5 = 20 (critical) → current 4 × 5 = 20 (critical) → projected residual 2 × 4 = 8 (medium).

Basis — Last sampled restore exceeded target.

Related control actions — A.5.30, A.5.37, A.7.10, A.8.13.

- F04 (BK01) — Sample restore exceeded target hours

- Proposed action — Restore representative system from protected backup.
- Evidence — Timestamped restore log.
- Verification — Successful restore within 4h, data integrity verified.
- Decision — Request owner and ISMS lead review after verification.

## R04 · Excess permissions disclose payroll records

**HR manager · T04 · within 30 days**

Inherent 4 × 4 = 16 (critical) → current 3 × 4 = 12 (high) → projected residual 2 × 4 = 8 (medium).

Basis — Role access exists; evidence incomplete.

Related control actions — A.5.11, A.5.12, A.5.13, A.5.14, A.5.18, A.5.34, A.6.1, A.6.2, A.6.4, A.6.7, A.7.7, A.8.3, A.8.10, A.8.11, A.8.12, A.8.24.

- No linked exception in the sample. Effectiveness remains unconfirmed.

- Proposed action — Reconcile payroll access to job roles.
- Evidence — Role review and signed decisions.
- Verification — No unexplained access and exceptions recorded.
- Decision — Request owner and ISMS lead review after verification.

## R08 · Incomplete log retention delays investigation

**Security lead · T08 · within 30 days**

Inherent 4 × 4 = 16 (critical) → current 3 × 4 = 12 (high) → projected residual 2 × 3 = 6 (medium).

Basis — Retention target not met in sample.

Related control actions — A.5.5, A.5.24, A.5.25, A.5.26, A.5.27, A.5.28, A.5.35, A.8.15, A.8.16, A.8.17.

- F07 (L01) — Observed retention below scenario requirement
- F08 (L03) — Retrieval test not evidenced

- Proposed action — Set retention period and verify log coverage.
- Evidence — Retention report and retrieval test.
- Verification — Sample retains 90 days and can be retrieved.
- Decision — Request owner and ISMS lead review after verification.

## R09 · Lost traceability prevents verified product release

**Quality manager · T09 · within 30 days**

Inherent 3 × 5 = 15 (high) → current 3 × 5 = 15 (high) → projected residual 1 × 5 = 5 (medium).

Basis — Procedure exists; recovery exercise absent.

Related control actions — A.5.29.

- F05 (BK03) — Successful verified restoration not evidenced

- Proposed action — Test reconciliation of batch records after outage.
- Evidence — Quality-reviewed exercise record.
- Verification — All sample batches reconciled before release.
- Decision — Request owner and ISMS lead review after verification.

## R10 · Phishing leads to unauthorised email access

**IT manager · T10 · within 30 days**

Inherent 4 × 4 = 16 (critical) → current 3 × 4 = 12 (high) → projected residual 2 × 4 = 8 (medium).

Basis — Awareness sample incomplete; MFA partial.

Related control actions — A.5.4, A.6.3, A.6.8, A.8.23.

- F09 (TR03) — Required awareness training incomplete

- Proposed action — Complete phishing awareness and MFA review.
- Evidence — Training register and MFA report.
- Verification — All in-scope staff reviewed and overdue training assigned.
- Decision — Request owner and ISMS lead review after verification.

## R02 · Ransomware disrupts scheduling and dispatch

**Operations manager · T02 · within 45 days**

Inherent 4 × 5 = 20 (critical) → current 3 × 5 = 15 (high) → projected residual 2 × 4 = 8 (medium).

Basis — Manual fallback documented but untested.

Related control actions — A.8.6, A.8.14.

- No linked exception in the sample. Effectiveness remains unconfirmed.

- Proposed action — Test fallback against one scheduling outage tabletop.
- Evidence — Exercise record and approval.
- Verification — Fallback completes within agreed business limit.
- Decision — Request owner and ISMS lead review after verification.

## R07 · Unverified change affects order integrity

**Finance manager · T07 · within 45 days**

Inherent 3 × 4 = 12 (high) → current 3 × 4 = 12 (high) → projected residual 2 × 4 = 8 (medium).

Basis — Change records assumed but no sample supplied.

Related control actions — A.5.3, A.5.8, A.5.32, A.5.33, A.8.4, A.8.25, A.8.26, A.8.27, A.8.28, A.8.29, A.8.31, A.8.32, A.8.33, A.8.34.

- No linked exception in the sample. Effectiveness remains unconfirmed.

- Proposed action — Sample three application changes.
- Evidence — Approved tickets and rollback tests.
- Verification — All sampled changes authorised and tested.
- Decision — Request owner and ISMS lead review after verification.

## R11 · Heat event interrupts server availability

**Facilities lead · T11 · within 60 days**

Inherent 3 × 4 = 12 (high) → current 2 × 4 = 8 (medium) → projected residual 1 × 4 = 4 (low).

Basis — Cooling monitoring assumed; escalation untested.

Related control actions — A.7.1, A.7.2, A.7.3, A.7.4, A.7.5, A.7.6, A.7.8, A.7.11, A.7.12, A.7.13.

- No linked exception in the sample. Effectiveness remains unconfirmed.

- Proposed action — Review cooling alarms and heat-response procedure.
- Evidence — Alarm test and facilities review.
- Verification — Escalation route tested and availability risks reviewed.
- Decision — Ask the owner to document a decision after verification.

## R12 · Supplier outage or weak assurance exposes information

**Procurement lead · T12 · within 60 days**

Inherent 3 × 4 = 12 (high) → current 3 × 4 = 12 (high) → projected residual 2 × 4 = 8 (medium).

Basis — Supplier review evidence not supplied.

Related control actions — A.5.20, A.5.21, A.5.23, A.5.31, A.8.30.

- No linked exception in the sample. Effectiveness remains unconfirmed.

- Proposed action — Review key supplier recovery and access obligations.
- Evidence — Contract and supplier assurance review.
- Verification — Critical obligations reviewed and exceptions owned.
- Decision — Request owner and ISMS lead review after verification.

