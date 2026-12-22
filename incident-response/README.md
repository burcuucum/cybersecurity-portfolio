# Incident response: suspicious email and endpoint activity

A fictional employee reports an invoice-related email after unusual endpoint activity. The objective is to correlate mail, proxy, DNS, endpoint and firewall records without assuming that every related event is malicious.

## Evidence and reproduction

The [input file](evidence/events.csv) contains eight synthetic observations. Domains use reserved example suffixes and IP addresses use documentation ranges.

```bash
python timeline.py evidence/events.csv --host WS-03 --user a.reed --output reports/timeline.csv
python -m unittest -v
```

Seven relevant records were selected; the unrelated event was excluded. Two unit tests passed. See [the timeline](reports/timeline.csv) and [the incident report](reports/incident-report.md).

No malware was downloaded or executed. No endpoint was actually isolated, and the source records do not contain a file hash or packet payload.
