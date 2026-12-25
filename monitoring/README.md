# Which authentication events need a closer look?

[Investigate a successful Ubuntu SSH sign-in](ssh/README.md) · Real journal records from 25 December, separate from the HTTP exercise below.

I checked the SHA-256 digest of the original local application log against the assessment report before rebuilding the [UTC timeline](timeline.csv). The file contained 80 distinct events, including 28 failures. The timeline selects the 20 records from the three sources that triggered the original rule.

| Events | Evidence | Triage |
|---|---|---|
| L0061–L0068 | Seven failures on one account followed by a success | Check whether the account holder recognises the session. Review subsequent actions before deciding whether access was unauthorised. |
| L0069–L0074 | Six failures across six accounts | Investigate the source and check for a misconfigured client. No success appears in this group. |
| L0075–L0080 | Five failures and a success | The exercise labels this as a benign retry. The events alone do not explain why the user retried. |

Raising the single-account threshold from five to seven reduced false positives from one to zero in this sample. I would keep the original rule for comparison until a separate set of records shows what the higher threshold misses. The source aliases refer to loopback traffic. These are HTTP events.

Rebuild the timeline with [the review script](../assurance/review.py). The existing scenario labels supply the test outcomes. The log itself cannot establish intent.

## Ubuntu SSH | Was this a failed login?

On 24 December 2026 I checked the current boot with `journalctl -b -u ssh -n 8`. It returned no entries. I made one TCP connection from the Mac to the Ubuntu guest on the host-only network, read the SSH identification line and closed the connection without supplying credentials.

| UTC | Observation |
|---|---|
| 13:01:22.752945 | The Mac started the check. Its local port was 50496 and the response began with SSH-2.0. |
| 13:01:23 | The guest journal showed service start-up, IPv4 and IPv6 listeners on port 22 and a closure from port 50496. |

The first view cut off the source port. Repeating the query with `-o cat` showed the whole message. I matched the port and the host address. These lines are transcribed from the console with the address replaced by a label.

```text
Server listening on 0.0.0.0 port 22.
Server listening on :: port 22.
Connection closed by [lab host] port 50496
```

**Decision** — Close as expected lab activity. The source, timing and port match the controlled connection. A rule counting failed passwords should exclude this closure. No authentication outcome was observed. A listener alone cannot establish reachability from another network. I did not change the SSH configuration.
