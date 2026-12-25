# How long did the SSH session last?

[Follow-up investigation](follow-up.md) · Session accounting and [effective SSH settings](follow-up.md#what-did-the-ssh-server-allow) on the Ubuntu guest.

I matched a password sign-in from my Mac to a session on my Ubuntu VM. The recorded interval between PAM opening and closing the session was **36 seconds**. I would close the sign-in alert as expected lab activity and keep a separate question open about a logout error.

[Redacted journal transcript](journal.txt) · [UTC timeline](timeline.csv) · [Check the records](verify.py)

## 25 December 2026 · UTC

| Time | Evidence | Interpretation |
|---|---|---|
| 08:14:49 | PID 1653 accepted a password from client port 49554 and PAM opened a session. | The source address matched the Mac’s bridge100 address. |
| 08:15:25 | PID 1653 reported a logout error. | The message gives no cause. |
| 08:15:25 | PID 1716 recorded a client disconnect with reason 11 and the same source address and port. | This agrees with my account of leaving the session. |
| 08:15:25 | PID 1653 recorded the PAM close. | The session closed despite the separate error. |

```mermaid
sequenceDiagram
    participant M as Mac
    participant S as Ubuntu SSH
    participant P as PAM
    S-->>M: Password accepted at 08:14:49 UTC
    S->>P: Session opened
    Note over S,P: 36 seconds between PAM records
    Note over S: Logout error at 08:15:25
    M->>S: Disconnect by user
    S->>P: Session closed
```

## Why the first query missed the ending

I read the current boot from the local UTM console. The service query showed acceptance and opening but no close. Filtering by the syslog identifier showed all six lines. I kept the overlapping events only once.

```sh
journalctl -b -u ssh -n 10 --utc -o short-iso
journalctl -b -t sshd-session --utc -o short-iso
```

The second command filters on the **syslog identifier** shared by multiple processes. I matched the PAM records by PID and account, then linked the disconnect via the client address and port. Requiring a single PID for every event would have missed the disconnect. On a busy system I would also constrain the time window, guest and boot to avoid matching a reused port.

## Triage and limits

The VM had one UTM host-only adapter and no configured port forwards. The guest console showed no default route in either IP family. These observations support the lab scope but do not prove that every possible path was isolated.

I ran `whoami`, `date -u` and `hostname` before typing `exit`. This is my account of the exercise. The SSH records cannot establish which commands ran. Events within the same second follow the displayed journal order. The error alone does not establish a failed login or an abandoned session. I checked for recurrence and reviewed the available accounting files in the follow-up.

The transcript was copied by hand from the Ubuntu console. Brackets replace the hostname, account, user ID and client address. The earlier pre-authentication check and the HTTP and Azure exercises are outside this dataset. Run `python3 verify.py` here to rebuild the timeline on standard output. The script checks the transcription for consistency and cannot authenticate the original journal.
