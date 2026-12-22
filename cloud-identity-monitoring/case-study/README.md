# Cloud identity: sequence-aware detection draft

The earlier success-after-failures investigation query can count old failures again when there are multiple successes in one window. This follow-on proposes a sequence-aware design: a previous success closes its own attempt sequence; later successful sign-ins should not re-use earlier failures.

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

[Platform evidence plan](../../PLATFORM-EVIDENCE-PLAN.md).
