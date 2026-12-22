# Proposed plant architecture
The diagram below maps a conceptual Purdue-style hierarchy to risk-based zones. This is not a compliant reference architecture, a firewall configuration or a real network. The independent safety zone is deliberately excluded from cyber testing; any interface or dependency with safety must be validated by authorised safety engineers.

```mermaid
flowchart TB
  subgraph Z4["Z4 Enterprise (L4/5)"]
    IT["Business identity / ERP"]
  end
  subgraph DMZ["ZDMZ Industrial DMZ"]
    J["Controlled vendor jump / transfer broker"]
  end
  subgraph Z3["Z3 Site operations (L3)"]
    SCH["Scheduler"]
    HIS["Historian / batch records"]
    BAK["Protected configuration store"]
  end
  subgraph Z2["Z2 Supervisory (L2)"]
    HMI["HMI"]
    ENG["Engineering station"]
  end
  subgraph Z1["Z1 Control (L1)"]
    PLC["PLC"]
  end
  subgraph Z0["Z0 Field (L0)"]
    FIELD["Sensors / actuators"]
  end
  subgraph ZS["ZS Independent safety zone"]
    SAFE["Safety functions; separate authority"]
  end
  IT -->|C01| J
  J -->|C02| SCH
  J -.->|C06 controlled support| ENG
  SCH -->|C03| HMI
  HIS --- HMI
  BAK -. offline controlled recovery .-> ENG
  HMI -->|C04| PLC
  ENG -. authorised changes only .-> PLC
  PLC -->|C05| FIELD
```

[Conduits](../data/conduits.csv) describe purpose, direction policy, and assurance evidence. Apply documented least privilege and default-deny at boundaries, validate in a non-production authorised environment, and use named time-limited vendor access with session oversight. No direct enterprise-to-controller route is proposed. The system under consideration, detailed risk assessment, target security levels (SL-T) and security requirements need specialist validation. Do not infer IEC 62443 certification from this concept.

Sources: [ISA-62443-3-2](https://www.isa.org/standard/isa-62443-3-2), [NIST SP 800-82 Rev. 3](https://csrc.nist.gov/pubs/sp/800/82/r3/final).
