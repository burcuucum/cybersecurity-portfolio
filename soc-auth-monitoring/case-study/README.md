# Authentication monitoring: owned HTTP laboratory

A small loopback-only service accepts sign-ins from disposable test accounts; the lab executes genuine HTTP requests and captures the service's own authentication log. It demonstrates evidence-based detection and tuning through SQLite, without requiring Wazuh, Splunk or an Azure tenant.

![Actual lab results](evidence/results.png)

## Outcome
80 genuine local requests (52 successful, 28 denied), 43 source scenarios. A five-failure threshold and multi-account check identified three candidate sources; two were labelled escalation scenarios and one a legitimate typo in the authored exercise. At source level this yields 2 TP, 1 FP, 0 FN and 40 TN. Precision 67% and recall 100% describe this labelled, small, same-run sample only.

The seven-failure alternative suppresses this specific typo, but would miss other legitimate escalation cases involving five failures. Its apparent improvement is not independent validation. A better analyst would enrich with identity, device context, MFA and account-owner verification rather than blindly raise the threshold.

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

No actual malicious credential activity, Windows Event Logs, Linux journal events or real SIEM utilisation is claimed. Events were authored by the temporary application, not drawn from employer data. The SQL success check is an investigation window rather than a production sequence detector; the cloud exercise separately implements sequence reset.

## Evidence
- [Actual JSONL log](evidence/application-auth.jsonl) · [Ground truth scenarios](evidence/scenario-labels.json) · [JSON SQL findings and log hash](reports/detection-assessment.json)
- [Local execution transcript](evidence/execution.txt) · [Source and SQL](scripts/local_auth_lab.py) · [Tests](tests/test_lab.py)

```sh
python scripts/local_auth_lab.py
python -m unittest discover -s tests -v
```

The HTTP server binds only 127.0.0.1 and sends requests exclusively to itself. All accounts and passwords are disposable; no password values are logged. The data is original and contains no external dataset. Timing and hash can change on each actual run. Compare the stable scenario counts, not bytes.

**Next:** obtain actual Windows/Linux authentication logs only from an authorised lab; verify ingestion, field mapping, false-positive controls and scheduled rules in an approved SIEM. See [platform evidence plan](../../PLATFORM-EVIDENCE-PLAN.md).
