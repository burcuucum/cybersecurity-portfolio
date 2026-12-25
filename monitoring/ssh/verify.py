"""Check the six redacted records from this single case. No network access."""
from datetime import datetime
from pathlib import Path
import re
import sys

lines = Path(__file__).with_name('journal.txt').read_text().splitlines()
events = ['Accepted password', 'pam_unix(sshd:session): session opened',
          'syslogin_perform_logout:', 'Received disconnect', 'Disconnected from user',
          'pam_unix(sshd:session): session closed']
if len(lines) != len(events):
    raise ValueError('Unexpected record count')
times, pids, endpoints = [], [], []
print('utc,pid,event')
for line, event in zip(lines, events):
    stamp, guest, process, message = line.split(' ', 3)
    pid = re.fullmatch(r'sshd-session\[(\d+)\]:', process)
    if not pid or guest != '[guest]' or not message.startswith(event):
        raise ValueError('Check event order and source')
    times.append(datetime.fromisoformat(stamp))
    pids.append(pid[1])
    if ' port ' in message:
        endpoints.append(re.search(r'(\S+) port (\d+)', message).groups())
    print(stamp, pid[1], message, sep=',')
if (times != sorted(times) or len(set(endpoints)) != 1 or len(endpoints) != 3
        or len({pids[i] for i in (0,1,2,5)}) != 1 or pids[3] != pids[4]
        or 'disconnected by user' not in lines[3]
        or any('[user]' not in lines[i] for i in (0,1,4,5))):
    raise ValueError('Review correlation before using this timeline')
print('PAM interval in seconds', (times[5]-times[1]).total_seconds(), file=sys.stderr)
