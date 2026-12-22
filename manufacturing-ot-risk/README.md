# Manufacturing and OT cybersecurity risk assessment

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
