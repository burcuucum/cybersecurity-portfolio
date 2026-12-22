# Evidence-led incident investigation: email and network specimen

An employee receives a suspicious invoice message. Assess candidate indicators and uncertainty using a harmless original .eml and a small authored binary PCAP fixture, alongside the earlier [scenario timeline](../reports/incident-report.md).

![Packet sequence from actual parser output](evidence/results.png)

**Result:** parsed message headers and calculated its SHA-256 and attachment SHA-256; decoded five packets, including a DNS query/response and TCP handshake to a documentation address. Correlated the reserved hostname and address in the specimen to the scenario. A handshake is not evidence of payload transfer, malware execution or exfiltration. The packet fixture was generated, not captured from a live network. Raw capture permission was unavailable in this runtime. No malware, URL visitation or VirusTotal uploads occurred.

## Investigation
| Observation | Interpretation | Next evidence |
|---|---|---|
| Authored SPF/DMARC fail, DKIM none | Sender authenticity requires examination; header alone not independently verified | Mail gateway logs and full headers |
| DNS query / response | Fixture domain resolved to documentation address | Resolver evidence, TTL and query process |
| TCP handshake | Transport connection established in fixture | Endpoint process, packet payload and proxy evidence |
| Attachment hash | Hash of harmless text, exact file identity | In real incident acquire and hash safely; verify policy first |

Priority: suspected phishing-related activity, no confirmed compromise. Preserve original evidence and hashes, confirm scope, escalate to the incident owner, isolate only if authorised, review endpoint and sign-in telemetry, determine verified indicators, and record root cause and recovery findings. Avoid equating a matched indicator to attribution.

## Evidence and reproduction
- [Harmless message](data/suspicious-message.eml) · [Synthetic PCAP](evidence/synthetic-packets.pcap) · [Packet summary](reports/packet-summary.csv) · [IOC register](reports/ioc-register.csv)
- [Full analysis, hashes and provenance](reports/evidence-analysis.json) · [Execution transcript](evidence/execution.txt)

```sh
python scripts/analyse_evidence.py
python -m unittest discover -s tests -v
```

The minimal binary parser supports only this classic raw IPv4 PCAP format; it is not a replacement for Wireshark. Open the downloaded specimen in Wireshark or use an authorised lab capture; inspect DNS and TCP details and record your own screenshots. Documentation domains/addresses must not be submitted as actionable threat intelligence. [Evidence plan](../../PLATFORM-EVIDENCE-PLAN.md).
