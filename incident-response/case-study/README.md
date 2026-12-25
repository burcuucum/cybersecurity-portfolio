# Investigating a suspicious invoice

I used Python to extract indicators from a synthetic email and TShark to check whether a matching DNS lookup led to a connection.

## What the five frames show

I checked the synthetic PCAP with TShark. The SYN appeared 119 seconds after the DNS request. The three TCP frames carried zero bytes of application data. I could establish the handshake, but I could not tell whether anyone opened a page. I would check the browser or proxy records for the same time before escalating a claim of data transfer.

```mermaid
sequenceDiagram
    participant C as Test client
    participant D as DNS resolver
    participant S as Example server
    C->>D: 1 · DNS request
    D-->>C: 2 · DNS answer
    C->>S: 3 · SYN
    S-->>C: 4 · SYN-ACK
    C->>S: 5 · ACK
```

Run `sh check-packets.sh` from this directory and compare [the TShark fields](evidence/tshark.csv). The [live ICMP capture](../../network/README.md) is a separate exercise involving only my Mac and Ubuntu VM.

## Scenario

An employee receives a suspicious invoice message. Assess candidate indicators and uncertainty using a harmless original .eml and a small authored binary PCAP fixture, alongside the earlier [scenario timeline](../reports/incident-report.md).

![Packet sequence from actual parser output](evidence/results.png)

The email and packet file are synthetic. I calculated the message and attachment hashes and checked the packet sequence without opening any links. The [live network test](../../network/README.md) used different traffic.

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

The minimal binary parser supports only this classic raw IPv4 PCAP format; it is not a replacement for Wireshark. The specimen can be opened in Wireshark to inspect DNS and TCP fields. Documentation domains/addresses must not be submitted as actionable threat intelligence.
