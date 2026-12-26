# Cybersecurity and IT risk

I hold CompTIA A+ and I’m studying for CySA+. I use a small home lab to practise investigating security events. My risk projects look at how a fictional food manufacturer could make decisions about access, recovery and safe production.

[Lab evidence](#lab-evidence) · [Risk and recovery](#risk-and-recovery) · [Reproduce the work](#reproduce-the-work)

## Featured investigation · Nessus on Ubuntu

I tested whether I could block ICMP timestamp replies without losing ping or SSH access. After a reboot, Nessus no longer reported the original Medium finding. The firewall counted three dropped requests. I also checked what the counters could tell me about the source.

[Before and after screenshots](vulnerability-management/nessus/README.md#scan-comparison) · [Executive summary](vulnerability-management/nessus/Executive-Summary.pdf) · [Change and rollback](vulnerability-management/nessus/Change-Record.md)

## Lab evidence

| Investigation | What I found | Evidence |
|---|---|---|
| [Ubuntu SSH](monitoring/ssh/README.md) | I matched a 36-second session across two processes and investigated a logout error. | [Journal](monitoring/ssh/journal.txt) · [SSH settings](monitoring/ssh/follow-up.md) |
| [Authentication monitoring](soc-auth-monitoring/case-study/README.md) | Three sources triggered alerts across 80 local HTTP requests. One was a benign retry. | [Timeline and SSH check](monitoring/README.md) |
| [Cloud identity](cloud-identity-monitoring/case-study/README.md) | Seven synthetic cases in Azure Data Explorer matched the Python reference. | [KQL and results](cloud/README.md) |
| [Incident response](incident-response/case-study/README.md) | A synthetic email and a five-frame capture linked a domain to a TCP connection. The frames contained no application data. | [TShark output](incident-response/case-study/evidence/tshark.csv) |
| [Web configuration](vulnerability-management/case-study/README.md) | Four checks failed on the first local service and passed on a second, hardened instance. | [Response comparison](vulnerability-management/case-study/comparison.txt) |

### Why count a successful sign-in only once?

After five failed attempts, two successful sign-ins could trigger two alerts for the same failures. I tested a rule that starts a new count after each success. The **repeat** case below produced one alert.

![Azure Data Explorer results for all seven synthetic test cases](cloud/adx-results.jpg)

[Run the query](cloud/validate.kql) · [Check the counts](cloud/compare.py)

### A connection that initially failed

I checked the Ubuntu guest’s active address after two unsuccessful ping tests. Using the address shown in its routing table, I captured three requests and three replies on the Mac’s virtual bridge. [Read the network investigation](network/README.md) or [inspect the six frames](network/frames.csv).

## Risk and recovery

| Case study | Decision | Working file |
|---|---|---|
| [ISO 27001 risk and audit exercise](iso27001-risk/case-study/README.md) | Keep a recovery risk open after a sample restore missed its target by 96 minutes. [Review all 93 controls](iso27001-risk/case-study/review/README.md), including one open decision. | [Baseline workbook](iso27001-risk/case-study/ISMS-Audit-Workbook.xlsx) |
| [Manufacturing OT continuity](manufacturing-ot-risk/case-study/README.md) | Challenge a two-hour controller recovery target when its configuration store has four hours to recover. | [OT workbook](manufacturing-ot-risk/case-study/OT-Risk-and-Continuity.xlsx) |

[Compare recovery targets, evidence and dependencies](assurance/README.md). Both assessments use fictional records. The target ratings describe possible outcomes if the proposed controls work.

## Reproduce the work

Each case study links to its inputs, method and limitations. From a case-study directory, run the tests with Python 3.10 or later.

```sh
python3 -m unittest discover -s tests -v
```

[GitHub Actions](https://github.com/burcuucum/cybersecurity-portfolio/actions/workflows/verify.yml) · [Earlier local test record](VERIFICATION.md)

The [case study brief](Cybersecurity-Case-Studies.pdf) and [foundation exercises](Cybersecurity-Portfolio.pdf) are earlier PDF snapshots. They predate the live ICMP capture, SSH journal check and Azure test. The PDFs also predate the Nessus baseline. I have not deployed a Sentinel rule or completed an ISO conformity audit.
