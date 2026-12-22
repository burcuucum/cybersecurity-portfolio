# Manufacturing and OT cybersecurity risk assessment

**[Open the expanded case study with new evidence and deliverables](case-study/README.md)**

## Case study at a glance

**Objective:** Prioritise risks to availability, safety and quality at a fictional food processing site, and translate downtime into an illustrative business impact.

**Tools and skills:** IT/OT zoning · Excel · risk assessment · Python production-impact model

**Outcome:** 6 documented risks; 4 calculated downtime scenarios.

![Manufacturing Ot Risk — results from the offline exercise](evidence/results-dashboard.png)

*The dashboard combines the risk register and model output. The Excel model lets the reviewer change its assumptions.*

[View the actual local execution log](evidence/execution.txt)

## Investigation and assessment approach

Identify operational assets and dependencies, rank risk scenarios, propose assurance controls and continuity actions, then compare downtime at 1, 4, 8 and 24 hours.

[Download Excel OT risk assessment](Manufacturing-OT-Risk-Assessment.xlsx) · [Risk register CSV](ot-risk-register.csv) · [Risk register preview](evidence/risk-register-preview.png) · [Impact model preview](evidence/impact-model-preview.png)

## Project details

A fictional food processing facility relies on packaging lines, operator interfaces, engineering workstations, production scheduling and vendor maintenance. This exercise connects cybersecurity decisions to availability, product quality and safe operations.

It uses no confidential employer information, real machine identifiers or live production networks.

## High-level architecture (proposed)

```mermaid
flowchart TB
    A[Business IT and identity] --> B[Controlled IT/OT boundary]
    B --> C[Industrial DMZ: approved services]
    C --> D[OT firewall and authorised paths]
    D --> E[Engineering workstation]
    D --> F[Operator HMI]
    E --> G[PLC control network]
    F --> G
    H[Supplier remote support] --> C
```

This is a conceptual zoning model, not an installation or network configuration. No change to PLCs, safety controllers or live production infrastructure is proposed without engineering authorisation and validation.

## Material

- [Risk assessment](ot-risk-register.csv): operational threats, owner and controls.
- [Recovery plan](recovery-plan.md): responsibilities and continuity priorities.
- [Controls and assurance](controls-assurance.csv): what evidence would support implementation.
- [Production impact model](impact-model.py): illustrative downtime sensitivity, not actual financial data.

Run `python impact-model.py` to generate a scenario comparison. Assumptions and results must be verified by operations and finance before using the figures to make decisions.

## Excel workbook preview

The workbook contains the OT risk register, a five-by-five risk matrix, an impact calculator and control assurance evidence. Change the highlighted likelihood and impact inputs or the production-rate and contribution assumptions to explore alternatives.

![Rendered production impact sheet from the Excel workbook](evidence/impact-model-preview.png)

[Download the editable workbook](Manufacturing-OT-Risk-Assessment.xlsx)
