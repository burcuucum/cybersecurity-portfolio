# Can the business recover on time?

I checked two fictional manufacturing exercises. I used the sample records to separate three questions. Did the restore finish on time? Was the restored data checked? Could the services it depends on be ready in time?

## ISMS | A successful restore can still miss its target

| Sample | Target | Recorded time | Decision |
|---|---:|---:|---|
| BK01 | 4 h | 5.6 h | Keep R03 open. The restore took 96 minutes too long. |
| BK02 | 8 h | 6.5 h | This sample met both time and integrity checks. |
| BK03 | 4 h | 3.2 h | Request an integrity check before relying on the restored records. |

The infrastructure lead could time each stage of BK01 and repeat the exercise with the same dataset. I would ask for the start and finish times, an integrity check and confirmation that the service worked. R03 stays at 20 until the owner reviews the evidence.

The log sample shows a similar issue. L01 passed retrieval but held 30 of the required 90 days. L03 held 92 days but retrieval was untested. I would request a dated search for a record near the retention limit in both cases.

![Number of ISMS risks by likelihood and impact](iso27001-risk.svg)

Each cell counts risks. Darker cells contain more records. The 12 target ratings assume the proposed actions work. These are exercise criteria. I did not consult a licensed copy of ISO/IEC 27001 or assess conformity.

## OT | A dependency takes longer than the service it supports

```mermaid
flowchart LR
 B05["Configuration store · 4 h"] --> B03["Controller baseline · 2 h"]
 B03 --> B02["Operator interface · 2 h"]
 B03 --> B04["Traceability · 2 h"]
 B06["Identity support · 6 h"] --> B01["Scheduling · 8 h"]
```

Arrows run from prerequisite to dependent service. If all services fail together and the store takes its full four hours, the controller baseline misses its two-hour objective before validation starts. Even an on-time controller recovery leaves no margin for the interface or traceability checks.

For OT-R05 and OT-R08, I would first ask the controls engineer to demonstrate access to an independently held, approved copy in a test environment. Record the firmware match, elapsed time and validation result. Keep restart and batch release decisions with the safety and quality leads. No equipment was connected and no recovery time was measured.

![Number of OT risks by likelihood and impact](manufacturing-ot-risk.svg)

The ten OT risks use the same count scale. A low count can still include a severe safety risk. The target panel is a projection.

## Repeat the calculation

From the repository root run `python3 assurance/review.py .`. The script reads both case-study risk registers, the restore sample, BIA and local authentication records. It rebuilds the matrices and SOC timeline. Compare its output with [the recorded calculation](results.txt). Headroom is the dependent service objective minus its prerequisite objective. It excludes hands-on restoration time.
