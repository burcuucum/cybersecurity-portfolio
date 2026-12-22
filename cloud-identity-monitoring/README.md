# Cloud identity monitoring — Sentinel KQL exercise

**[Open the expanded case study with new evidence and deliverables](case-study/README.md)**

## Case study at a glance

**Objective:** Design cloud sign-in analytics that flag repeated credential failures, multi-account failures and a suspicious success after failures.

**Tools and skills:** Microsoft Sentinel KQL (draft) · Entra ID sign-in schema · Python · CSV fixtures

**Outcome:** 3 candidate queries; 3 offline Python reference checks passed.

![Cloud Identity Monitoring — results from the offline exercise](evidence/results-dashboard.png)

*The dashboard shows expected results calculated in Python. No live Azure or Microsoft Sentinel query execution is claimed.*

[View the actual local execution log](evidence/execution.txt)

## Investigation and assessment approach

Choose the relevant SigninLogs fields, define credential-failure thresholds and time windows, draft the KQL and independently calculate expected results from synthetic sign-ins.

[Query files](queries/) · [Fixture sign-ins](data/signins.csv) · [Expected results](reports/expected-results.json) · [Reference checker](offline_check.py)

## Project details

Three candidate analytics queries for Entra ID sign-in telemetry:
- [Repeated credential failures](queries/failed-signins.kql)
- [Multi-account failures](queries/multi-account-failures.kql)
- [Successful login after repeated failures](queries/success-after-failures.kql)

These queries use the Microsoft Sentinel SigninLogs schema (TimeGenerated, ResultType, IPAddress and UserPrincipalName). The sample checks error code 50126; other failure reasons deliberately do not count towards the credential-failure threshold.

## Validate the expected logic

```bash
python offline_check.py
```

The [fixture](data/signins.csv) is synthetic. The Python reference calculation passes three assertions and produces [expected results](reports/expected-results.json) for a fixed ten-minute window ending at 12:10 UTC on 1 December 2026.

**Important:** the KQL files are draft queries, not tested in a live Azure tenant. The independent Python check tests the intended logic, not KQL syntax or runtime execution.

## Next steps in an authorised workspace

Connect Entra sign-in telemetry, confirm the field types and sign-in error codes, and execute each query against test events. Replace the relative time expression with a fixed historical interval for static fixtures. Compare results, then configure scheduling, deduplication, entity mapping and alert suppression. Review shared IP and proxy behaviour before enabling automated response.

Reference: [Microsoft Learn — Sentinel sample KQL queries](https://learn.microsoft.com/en-us/azure/sentinel/datalake/kql-sample-queries).
