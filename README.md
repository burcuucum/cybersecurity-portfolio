# Cybersecurity project portfolio

Practical security case studies covering SOC monitoring, incident response, vulnerability management, governance, cloud identity and operational technology.

**[Open the portfolio report (PDF)](Cybersecurity-Portfolio.pdf)** — a readable summary of every project, with charts, findings, results and links to evidence. No technical setup is required to review it.

## Projects at a glance

Open any case study to see its visual results, methodology, execution log and supporting files.

| Project | Result | Main skills | Visual evidence |
| --- | --- | --- | --- |
| [SOC authentication monitoring](soc-auth-monitoring/README.md) | 29 events → 6 alerts; 13 tests passed | Python, log analysis, detection and triage | [View results](soc-auth-monitoring/evidence/results-dashboard.png) |
| [Incident response investigation](incident-response/README.md) | 7 relevant records correlated; incident report | DNS, firewall, endpoint, timeline | [View results](incident-response/evidence/results-dashboard.png) |
| [Vulnerability management](vulnerability-management/README.md) | 6 findings → 3 on follow-up; 5 tests passed | CVSS-based prioritisation, remediation tracking | [View results](vulnerability-management/evidence/results-dashboard.png) |
| [ISO 27001 risk assessment](iso27001-risk/README.md) | 6 assets, 6 risks and 6 treatment actions | Risk assessment, ISMS, control evidence | [View results](iso27001-risk/evidence/results-dashboard.png) |
| [Cloud identity monitoring](cloud-identity-monitoring/README.md) | 3 KQL designs and 3 offline result checks | Microsoft Sentinel query design, identity telemetry | [View results](cloud-identity-monitoring/evidence/results-dashboard.png) |
| [Manufacturing OT security](manufacturing-ot-risk/README.md) | 6 OT risks and 4 downtime scenarios | IT/OT segmentation, recovery, business impact | [View results](manufacturing-ot-risk/evidence/results-dashboard.png) |

### Editable risk assessment workbooks

- [ISO 27001 risk assessment (Excel)](iso27001-risk/ISO27001-Risk-Assessment.xlsx) — asset inventory, risk register, scoring matrix, treatment plan and selected controls.
- [Manufacturing OT risk assessment (Excel)](manufacturing-ot-risk/Manufacturing-OT-Risk-Assessment.xlsx) — operational risk register, matrix, downtime calculator and assurance controls.

### Example: SOC detection results

![SOC authentication detection results](soc-auth-monitoring/evidence/results-dashboard.png)

The visual evidence is produced from the exercises’ actual local outputs. It does not depict a deployed security product.

All scenarios and datasets are fictional. The technical exercises use runnable local scripts, not production telemetry. The cloud KQL queries and Wazuh deployment have not been executed in a live environment.

---

## 1. SOC authentication monitoring

**Problem:** Authentication logs can generate a high volume of noise. How can an analyst isolate repeated failures and suspicious successes?

**Work:** Developed a Python detector over a 29-event JSONL dataset, with four configurable detection rules and evidence IDs for investigating each alert.

**Result:** Six alerts were generated (two high, four medium); all 13 unit tests passed.

| Signal | Alerts |
| --- | ---: |
| Repeated failures against one account | 2 |
| Failures across multiple accounts | 1 |
| Successful login after failures | 2 |
| Privileged group addition | 1 |

A successful login after six failures on WS-12 warranted investigation; a similar pattern on WS-07 could represent a legitimate password error.

[Project overview](soc-auth-monitoring/README.md) · [Triage report](soc-auth-monitoring/reports/triage.md) · [Detection output](soc-auth-monitoring/reports/alerts.json)

## 2. Incident response investigation

**Problem:** A suspicious invoice-related email was followed by unfamiliar endpoint and network activity.

**Work:** Correlated e-mail, proxy, DNS, endpoint and firewall logs into a timeline. Identified unrelated activity and assessed both the supported findings and unanswered questions.

**Result:** Seven relevant events were retained from eight fictional records; two automated tests passed. The incident was assessed as suspected compromise requiring verification, not confirmed data theft.

[Project overview](incident-response/README.md) · [Incident investigation report](incident-response/reports/incident-report.md) · [Timeline](incident-response/reports/timeline.csv)

## 3. Vulnerability management

**Problem:** How should a security team prioritise findings and decide whether a missing finding is actually resolved?

**Work:** Created a comparison tool using simulated scan exports, CVSS scores, asset criticality, exposure and scan coverage.

| Baseline | Follow-up | Interpretation |
| ---: | ---: | --- |
| 6 findings | 3 findings | 2 remain open; 1 is new |

**Result:** Four old findings were not observed during a covered rescan. This is not a verified remediation claim; change evidence and comparable scan settings are needed before closing tickets. All five tests passed.

[Project overview](vulnerability-management/README.md) · [Assessment](vulnerability-management/reports/assessment.md) · [Remediation tracker](vulnerability-management/reports/remediation-tracker.csv)

## 4. ISO 27001 risk assessment

**Problem:** A fictional food manufacturer needs a structured information security risk process.

**Work:** Produced an inventory, risk register, treatment plan, selected control applicability review, gap analysis and policy excerpt.

**Result:** Six assets and six risks were assessed. Identity compromise and supplier access received the highest inherent scores (20/25). The validation script checked scores, asset references and treatment associations. Target residual risks are proposed, not achieved.

[Project overview](iso27001-risk/README.md) · [Risk register](iso27001-risk/risk-register.csv) · [Gap review](iso27001-risk/gap-review.md) · [Treatment plan](iso27001-risk/treatment-plan.csv)

## 5. Cloud identity monitoring

**Problem:** Identify suspicious Entra ID sign-in patterns using Microsoft Sentinel-style queries.

**Work:** Designed three KQL queries for repeated failures, multi-account failures and a successful login after failures. Tested expected logic independently with a small synthetic dataset.

**Result:** All three Python reference checks passed. The KQL files still require execution in an authorised Sentinel workspace; a live Azure tenant was not used.

[Project overview](cloud-identity-monitoring/README.md) · [KQL queries](cloud-identity-monitoring/queries/) · [Expected outputs](cloud-identity-monitoring/reports/expected-results.json)

## 6. Manufacturing OT security

**Problem:** Assess cyber risks that could interrupt safe and reliable production in a fictional food-processing facility.

**Work:** Documented IT/OT boundaries, supplier access, backups, continuity, six risk scenarios and a downtime impact model.

**Result:** Ransomware propagation and compromised supplier access were prioritised. The model calculated four illustrative business-impact scenarios using stated assumptions, not real company financial data.

[Project overview](manufacturing-ot-risk/README.md) · [OT risk register](manufacturing-ot-risk/ot-risk-register.csv) · [Recovery plan](manufacturing-ot-risk/recovery-plan.md) · [Impact scenarios](manufacturing-ot-risk/impact-scenarios.csv)

---

## Reproduce the results

Python 3.10 or later is sufficient for the local exercises. Each project overview includes the relevant steps, inputs, outputs, limitations and references. The SOC, incident-response and vulnerability-management modules contain 20 unit tests in total; all passed in the local test environment.
