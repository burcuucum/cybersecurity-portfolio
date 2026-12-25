# Why did SSH report an error at logout?

[Console observations](observations.txt) · [Session transcript](journal.txt) · [UTC timeline](timeline.csv)

I found one matching message in the current boot’s visible journal. It came from the same process that recorded the PAM close at 08:15:25 UTC. The second search returned the original event again, so I kept the timeline at six events.

## Working explanation

The best lead is a problem updating the system’s record of logged-in users. The [OpenSSH discussion of this message](https://lists.mindrot.org/pipermail/openssh-bugs/2025-June/026900.html) points to the system logout function. On Linux, [logout(3)](https://www.man7.org/linux/man-pages/man3/login.3.html) looks for a matching terminal entry in utmp and tries to clear it.

When I checked later, /var/run pointed to /run and neither path resolved to a utmp file. These are two names for the same location. The historical wtmp file existed, but its size and modification time cannot tell me which session it recorded.

**Root cause remains open.** I have no snapshot of utmp at 08:15:25 or diagnostic identifying the failed operation. A missing file, an absent terminal entry or a failed update could each explain the result. The client disconnect and PAM close support normal session termination. The error matters if an investigation relies on session accounting alone.

At the next authorised login I would compare file availability and the presence of the matching terminal entry before, during and after the session, then check the same journal filter. A successful close with the same file state would weaken the missing-file explanation. I did not recreate accounting files, restart services or open another session.

## What did the SSH server allow?

On 25 December 2026 I checked the Ubuntu guest from its local console. My first check stopped at a restricted cloud-init file. With permission, I ran `sudo /usr/sbin/sshd -T` and filtered the output. This let me check the settings without changing permissions or restarting SSH.

![Selected SSH settings from the Ubuntu console](sshd-settings.png)

The red text highlights search matches. [Selected output](sshd-settings.txt) includes the authentication methods line further down the same screen. I transcribed the values and cropped the screenshot to exclude the prompt.

| Question | Finding |
|---|---|
| Was a key required? | The general policy allowed passwords and public keys. With `authenticationmethods any`, it did not require both. The journal confirms that this account used a password. I did not test a key. |
| Could root use a password? | `prohibit-password` rules out password and keyboard-interactive authentication for root. It leaves other methods possible. I did not test root access. |
| What limits applied? | The server allowed six authentication attempts per connection and 120 seconds to authenticate. The ten-session limit concerns sessions sharing one connection. None of these values establishes an account lockout policy. |
| Was PAM involved? | PAM was enabled and the journal recorded the opening and closing of the session. Keyboard-interactive authentication and empty passwords were disabled. |
| Could the client request forwarding? | The general policy allowed X11, agent, TCP and Unix socket forwarding. I found no evidence in the six records that any was used. |

For this shell-only exercise I would first review whether forwarding is needed. A host-only adapter and SSH forwarding permissions answer different questions. I would also confirm that an alternative login works before considering any change to password access. I made no SSH changes.

### Limits

The [server test](https://man.openbsd.org/sshd) parsed the configuration on disk without connection parameters. I did not evaluate user or address-specific Match rules, compare daemon start-up options or establish that every setting was in force during the earlier session. I used the [OpenSSH configuration manual](https://man.openbsd.org/sshd_config) to interpret the results. These settings do not establish why logout accounting failed.
