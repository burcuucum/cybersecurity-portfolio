# Cloud identity monitoring with Azure Data Explorer

Could two successful sign-ins reuse the same failures? I compared KQL results with a Python reference to check when the count resets.

## What I tested in Azure Data Explorer

I ran [seven synthetic scenarios](../../cloud/validate.kql) in a live Azure Data Explorer database. All seven counts matched the Python reference. The second success did not trigger a second alert. The separate SigninLogs query below remains a draft.

![Azure Data Explorer results grid with seven passing tests](../../cloud/adx-results.jpg)

[Reproduce the comparison](../../cloud/README.md) · [Result rows](../../cloud/adx-results.csv) · [Python check](../../cloud/compare.py)

## Original offline exercise

![Reference scenario results](evidence/results.png)

**Outcome:** seven offline reference cases matched expected results (including a different IP, failure code, duplicate ID, intervening success and schedule boundary). Two automated test methods passed. **The KQL has not been run or syntax-tested in Sentinel.** This is a candidate query, not a deployed detection.

- [Sequence-aware KQL draft](queries/sequence-aware-success.kql)
- [Python reference logic](scripts/sequence_reference.py) · [Scenario verification results](reports/sequence-verification.json) · [Execution transcript](evidence/execution.txt)

```sh
python scripts/sequence_reference.py
python -m unittest discover -s tests -v
```

The query uses a 15-minute input interval, 5-minute success schedule and 10-minute prior-failure window. It must be tested against actual schema/types (including unique sign-in ID), duplicate and simultaneous-time behaviour, ingestion lag and query expenses in an authorised tenant. Confirm intended event IDs and timestamps; implement deduplication, entity mapping, suppression and review false positives before enabling any alert. The Python reference is not a KQL runtime. No real account or tenant information is in this repository.

Reference: [SigninLogs schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs), [KQL common tasks for Sentinel](https://learn.microsoft.com/en-us/kusto/query/tutorials/common-tasks-microsoft-sentinel?view=microsoft-sentinel).
