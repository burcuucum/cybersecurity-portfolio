# Authentication alert triage

**Source:** synthetic event fixture, 1 December 2026 UTC. **Status:** tabletop lab, not a real compromise.

| Time UTC | Evidence | Initial assessment |
|---|---|---|
| 09:03 | E004–E008 | Repeated failures on WS-12 from 198.51.100.24 |
| 09:04 | E004–E010 | A success follows six failures for m.patel; escalate for account compromise investigation |
| 09:04:20 | E011 | Privilege change on another host; no evidence links it to the first alert |
| 09:12:15 | E012–E015 | Four distinct accounts targeted from one address; suspected password spray |
| 09:32:20 | E018–E022 | Repeated failures for j.wilson |
| 09:33:10 | E018–E023 | Success after failures; potential legitimate user activity, verify independently |

## Case priority

The WS-12 account merits priority because a successful sign-in immediately followed repeated failures from the same source. Evidence supports the sequence, not the attacker's identity or intent. Check identity sign-in records, MFA outcome and session/device context. Consult the account owner using a trusted contact channel. If unauthorised access is confirmed, revoke affected sessions and coordinate account recovery according to the organisation's incident policy.

The second case is consistent with password spraying (MITRE T1110.003). Since no password values are recorded, actual reuse of one password cannot be established. Review further failures across systems and the expected source IP ranges.

The privilege change needs a ticket or approved change record. The login alerts for j.wilson may be a false positive; the fixture labels the scenario as an ordinary password error, but real alert closure requires verification.

## Lessons

Tune by service-account behaviour and reliable device context, not by wholesale exclusion of internal IPs. Keep evidence IDs in alerts so an analyst can trace a finding back to its source. Report suspected compromise separately from confirmed impact.
