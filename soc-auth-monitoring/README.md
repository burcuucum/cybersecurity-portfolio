# SOC authentication monitoring lab

**[Open the expanded case study with new evidence and deliverables](case-study/README.md)**

## Case study at a glance

**Objective:** Analyse authentication activity, identify suspicious patterns and create evidence-linked alerts for a SOC analyst.

**Tools and skills:** Python 3 · JSONL authentication fixtures · four detection rules · unittest

**Outcome:** 29 events → 6 alerts (2 high, 4 medium); 13 automated tests passed.

![Soc Auth Monitoring — results from the offline exercise](evidence/results-dashboard.png)

*The dashboard below is generated directly from the detector output. It is not a Wazuh or Splunk screenshot.*

[View the actual local execution log](evidence/execution.txt)

## Investigation and assessment approach

Normalize the fixture events, order them by timestamp, apply rolling thresholds, inspect the resulting alerts and correlate each alert with its supporting event IDs.

[Detector source](detect.py) · [Sample events](data/auth-events.jsonl) · [Alerts (JSON)](reports/alerts.json) · [Analyst triage](reports/triage.md)

## Project details

## Scope

Build and test a small detection pipeline for Windows-style and Linux-style authentication events. It looks for repeated failures, distributed account targeting, a success after repeated failures and privileged group additions. The input is normalized synthetic JSONL, not raw Windows Event Log or Linux journal output.

This is an offline SOC exercise rather than a deployed Wazuh or Splunk installation.

## Run locally

Requires Python 3.10 or later. No packages or accounts are needed.

```bash
python detect.py data/auth-events.jsonl --output reports/alerts.json
python -m unittest discover -s tests -v
```

## Data flow

```mermaid
flowchart LR
    A[Endpoint authentication events] --> B[Normalized JSONL]
    B --> C[Validation and timestamp ordering]
    C --> D[Detection rules and time windows]
    D --> E[Alerts with event IDs]
    E --> F[Analyst triage and incident notes]
```

| Rule | Signal | Initial severity |
| --- | --- | --- |
| AUTH-001 | At least five failures for the same source, host and account in five minutes | Medium |
| AUTH-002 | Four distinct accounts with failures from one source in ten minutes | Medium |
| AUTH-003 | A success on the same source, host and account after five failures in ten minutes | High |
| AUTH-004 | Privileged group membership addition | Medium |

The window includes both endpoints. Rules 001 and 002 suppress repeated alerts while their threshold remains exceeded and re-arm when their window falls below it. Rule 003 resets a login sequence after a success.

## Results

29 fixture events produced six alerts: two high and four medium. All 13 unit tests passed, including cases for thresholds, duplicates, time windows and unrelated sign-ins.

The result includes false-positive candidates: a legitimate user can also mistype a password. A successful login is not proof of compromise. See the [investigation notes](reports/triage.md), the [machine-readable results](reports/alerts.json) and the [event schema](docs/event-schema.md).

## Extending the lab

For a live SIEM deployment, install agents only in an authorised isolated environment. Map Windows authentication or Linux authentication messages into this schema, confirm timestamps are in UTC, and compare the detector's output with the SIEM alert. The collector deployment and SIEM integration have not been performed here.

The approach is simple enough to review but has limitations: shared IP addresses, NAT, incomplete logs and fixed thresholds can generate noise or miss activity. Privileged changes need richer actor and target details.

References: [MITRE ATT&CK T1110](https://attack.mitre.org/techniques/T1110/), [Password Spraying T1110.003](https://attack.mitre.org/techniques/T1110/003/).
