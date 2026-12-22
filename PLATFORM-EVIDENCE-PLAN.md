# Next practical evidence to collect
Current evidence levels are intentionally distinguished. The local HTTP experiments were actually executed; GRC/OT use fictional tabletop inputs; the PCAP is an original synthetic file; Sentinel KQL is a design awaiting an authorised engine. Real platform access is not currently available. No paid service or installation was performed.

| Platform task | Completion test | Evidence to save |
|---|---|---|
| Windows/Linux + SIEM | Authorised isolated endpoint; generate a few benign sign-ins, ingest, filter and validate timestamps and event IDs; review normal-user false positives | Actual OS log export, SIEM query and result screenshot, rule configuration and alert triage |
| Wireshark | Open the authored PCAP to inspect its DNS and TCP fields first; next collect only traffic from your own authorised test session | PCAP, hash, filter, packet IDs, analyst's own screenshot |
| Vulnerability scanner | Scan an isolated system that you own or are explicitly authorised to test; compare identical scope/config before and after approved remediation | Scanner version, scope, date, raw exports, validated findings, change evidence and rescans |
| Sentinel | Use an approved workspace with test data. Validate all three earlier KQL drafts and new sequence rule; test expected matches and negative examples | Actual query result screenshot (redact identity/tenant details), query text, dataset description, test evidence |
| ISMS / OT | Work with a licensed standard and authorised fictional or lab evidence. Validate control applicability, risk acceptance, independent review and recovery objectives | Scenario review notes, evidence labelled as such, signed-off scope only with permission |

Use only authorised data. Wazuh installation is not required. Use an existing legal lab where possible rather than purchasing a platform. Do not publish room solutions if platform terms prohibit them, customer telemetry, employee PII, real credentials, company system details or license-restricted material. Record the tool version and actual run date; distinguish a screenshot of a generated chart from a platform screenshot.
