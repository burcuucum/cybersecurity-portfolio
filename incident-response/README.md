# Incident response: suspicious email and endpoint activity

**[Open the expanded case study with new evidence and deliverables](case-study/README.md)**

## Case study at a glance

**Objective:** Reconstruct a suspected phishing-related incident, separate relevant evidence from unrelated activity and recommend proportionate containment and investigation.

**Tools and skills:** Python 3 · CSV logs · timeline correlation · incident report

**Outcome:** 7 of 8 records retained in the timeline; 2 automated tests passed.

![Incident Response — results from the offline exercise](evidence/results-dashboard.png)

*The dashboard visualises the correlated timeline from the exercise records; it is not a live endpoint or firewall console.*

[View the actual local execution log](evidence/execution.txt)

## Investigation and assessment approach

Filter observations by affected host and user, sort linked events, record evidence identifiers, assess confidence and document what is still unknown.

[Timeline script](timeline.py) · [Input logs](evidence/events.csv) · [Timeline output](reports/timeline.csv) · [Incident report](reports/incident-report.md)

## Project details

A fictional employee reports an invoice-related email after unusual endpoint activity. The objective is to correlate mail, proxy, DNS, endpoint and firewall records without assuming that every related event is malicious.

## Evidence and reproduction

The [input file](evidence/events.csv) contains eight synthetic observations. Domains use reserved example suffixes and IP addresses use documentation ranges.

```bash
python timeline.py evidence/events.csv --host WS-03 --user a.reed --output reports/timeline.csv
python -m unittest -v
```

Seven relevant records were selected; the unrelated event was excluded. Two unit tests passed. See [the timeline](reports/timeline.csv) and [the incident report](reports/incident-report.md).

No malware was downloaded or executed. No endpoint was actually isolated, and the source records do not contain a file hash or packet payload.
