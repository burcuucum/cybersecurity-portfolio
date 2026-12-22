# Cybersecurity and risk portfolio

Six reproducible case studies covering information security governance, operational technology, security monitoring, incident response, vulnerability management and cloud identity. The work connects a manufacturing context to practical security decisions and entry-level analyst skills.

**[Executive portfolio brief (PDF)](Cybersecurity-Case-Studies.pdf)** · [Evidence and platform completion plan](PLATFORM-EVIDENCE-PLAN.md)

## Featured case studies
| Case | Evidence / outcome | Main deliverable |
|---|---|---|
| [ISMS planning and internal audit](iso27001-risk/case-study/README.md) | 12 risks, 9 exercise criterion exceptions; 23 of 93 SoA slots initially reviewed | [Risk and audit workbook](iso27001-risk/case-study/ISMS-Audit-Workbook.xlsx) |
| [Manufacturing OT risk and continuity](manufacturing-ot-risk/case-study/README.md) | 10 risk scenarios, 6 BIA services, 7 proposed zones; recovery decision gate | [OT risk and continuity workbook](manufacturing-ot-risk/case-study/OT-Risk-and-Continuity.xlsx) |
| [SOC authentication detection](soc-auth-monitoring/case-study/README.md) | 80 actual loopback test requests; SQL triage, 2 escalation scenarios and 1 false positive | [Detection assessment](soc-auth-monitoring/case-study/reports/detection-assessment.json) |
| [Incident response evidence](incident-response/case-study/README.md) | Parsed original synthetic email and five PCAP records; integrity hashes and IOC register | [Packet summary](incident-response/case-study/reports/packet-summary.csv) |
| [Vulnerability management](vulnerability-management/case-study/README.md) | Four real local web config observations before hardening; zero when retested | [HTTP response evidence](vulnerability-management/case-study/evidence/http-responses.json) |
| [Cloud identity monitoring](cloud-identity-monitoring/case-study/README.md) | Seven offline sequence scenarios match expected output; KQL live validation pending | [KQL draft](cloud-identity-monitoring/case-study/queries/sequence-aware-success.kql) |

## GRC and manufacturing
![ISMS risk and audit exercise results](iso27001-risk/case-study/evidence/results.png)

The risk register and selected SoA decisions connect identified threats to an owner, treatment, and verification criterion. Sample audit evidence is intentionally fictional; the analysis checks were executed. A licensed standard and actual evidence are needed for a real approved SoA and audit.

![OT continuity assessment results](manufacturing-ot-risk/case-study/evidence/results.png)

The OT study uses hypothetical food production, a conceptual topology, recovery objectives and a finance sensitivity model. No real employer data or equipment was accessed.

## Technical lab
![Local authentication monitoring results](soc-auth-monitoring/case-study/evidence/results.png)

The SOC and web-hardening tests run against self-owned, ephemeral loopback services. Their logs and HTTP response metadata are actual exercise output. The incident specimen is synthetic, and its email/packet parsing and hashes are genuine computation. Sentinel queries are drafts; no Windows, SIEM, Nessus or live packet capture execution is implied. See [remaining real-platform evidence](PLATFORM-EVIDENCE-PLAN.md).

## Reproduce
Python 3.10+ is sufficient for the case-study scripts and tests. Each expanded case includes the command, actual transcript, evidence source, findings and limitations. The script tools/render_case_study_results.py reproduces charts (matplotlib and Pillow optional for rendering). Charts and workbook views are explicitly not screenshots of security products.

Run each expanded project's test suite from its case-study directory:

```sh
python -m unittest discover -s tests -v
```

Review the actual case-specific results and [local verification report](VERIFICATION.md). [Hosted CI run 1](https://github.com/burcuucum/cybersecurity-portfolio/actions/runs/51162864158) completed successfully on both Python 3.10 and 3.12, including the baseline and expanded suites. GitHub Actions is configured to run them on pushes and pull requests.

## Foundation exercises
Earlier materials remain available: [ISO 27001](iso27001-risk/README.md), [OT](manufacturing-ot-risk/README.md), [SOC](soc-auth-monitoring/README.md), [Incident response](incident-response/README.md), [Vulnerability management](vulnerability-management/README.md), [Cloud identity](cloud-identity-monitoring/README.md). [Previous PDF summary](Cybersecurity-Portfolio.pdf) is retained as the original exercise baseline.
