# Triaging sign-in alerts in a local lab

[Ubuntu SSH session analysis](../../monitoring/ssh/README.md) · I traced a real sign-in across two process IDs and checked whether a logout error left the session open.

I wanted to see which failed sign-ins warranted investigation. I sent HTTP requests to a local Python service and used SQLite to compare the alerts with labelled test scenarios.

[Follow the timeline and Ubuntu SSH check](../../monitoring/README.md). I used the application log to review the alerts below. In a separate test, matching the source port on the Mac and Ubuntu helped me distinguish a connection closing from a failed password attempt.

![Actual lab results](evidence/results.png)

## Outcome
80 genuine local requests (52 successful, 28 denied), 43 source scenarios. A five-failure threshold and multi-account check identified three candidate sources; two were labelled escalation scenarios and one a legitimate typo in the authored exercise. At source level this yields 2 TP, 1 FP, 0 FN and 40 TN. Precision 67% and recall 100% describe this labelled, small, same-run sample only.

Raising the threshold to seven removed the false positive in this sample. It could also miss a shorter sequence. I would check the device, MFA result and account holder’s activity before changing the rule.

## Architecture and rules
```mermaid
flowchart LR
  A[Local test clients] --> B[Owned HTTP sign-in service]
  B --> C[Actual JSONL application log]
  C --> D[SQLite detection queries]
  D --> E[Per-source triage]
  E --> F[Compare with exercise labels]
```
| Signal | Query logic | ATT&CK context |
|---|---|---|
| Single-account failures | 5 failures within observed 10-minute window | [T1110.001](https://attack.mitre.org/techniques/T1110/001/) candidate |
| Multi-account failures | ≥4 distinct accounts, one source | [T1110.003](https://attack.mitre.org/techniques/T1110/003/) candidate |
| Success after failures | Same account and source with preceding failures | [T1078](https://attack.mitre.org/techniques/T1078/) investigation hypothesis only |

The SQL check groups events within a time window. The [Azure exercise](../../cloud/README.md) tests a separate rule that resets the count after a success.

## Evidence
- [Actual JSONL log](evidence/application-auth.jsonl) · [Ground truth scenarios](evidence/scenario-labels.json) · [JSON SQL findings and log hash](reports/detection-assessment.json)
- [Local execution transcript](evidence/execution.txt) · [Source and SQL](scripts/local_auth_lab.py) · [Tests](tests/test_lab.py)

```sh
python scripts/local_auth_lab.py
python -m unittest discover -s tests -v
```

The HTTP server binds only 127.0.0.1 and sends requests exclusively to itself. All accounts and passwords are disposable; no password values are logged. The data is original and contains no external dataset. Timing and hash can change on each actual run. Compare the stable scenario counts, not bytes.

The exercise covers local HTTP events. I have yet to test field mapping and false positives with operating system logs in a SIEM.
