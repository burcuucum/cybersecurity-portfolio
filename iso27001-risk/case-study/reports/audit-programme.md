# Internal audit exercise
**Objective:** practise evidence-based testing of selected ISMS control themes, not audit certification. **Criteria:** proposed scenario policies, selected ISO/IEC 27001:2022 references and the sample criteria below. **Scope:** six access records, three restore records, three patch records, three log records and four training records. The dataset is small and non-random and cannot support organisation-wide conclusions.

| Test | Selected Annex A refs | Procedure and criterion | Evidence |
|---|---|---|---|
| AC-01 | A.8.2, A.8.5 | Active privileged sample must use MFA and be reviewed within 90 days | access-sample.csv |
| AC-02 | A.5.19, A.5.22 | Expired vendor identities must not remain active | access-sample.csv |
| BC-01 | A.8.13, A.5.30 | Sample restores within target and verified integrity | restore-sample.csv |
| VM-01 | A.8.8 | Open overdue high priority records need approved exception | patch-sample.csv |
| LG-01 | A.8.15, A.8.16 | Confirm retention and retrieval | log-sample.csv |
| AW-01 | A.6.3 | Required training completed | training-sample.csv |

Audit method: verify input lineage, run evidence tests, record exceptions by record ID, reconcile finding count, assign corrective action with root-cause investigation and reviewer. Evidence is simulated; a failed criterion is an exercise finding, not an actual ISO nonconformity. The selected controls are not the full standard. Separately review clauses 4–10, SoA completeness, leadership approval and evidence before a formal audit can be represented.

Independence: the exercise assumes a reviewer distinct from treatment owners. Actual independence and management endorsement have not been demonstrated. Review corrective-action evidence rather than accepting a ticket marked closed.
