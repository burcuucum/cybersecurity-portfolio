"""Offline authentication monitoring over normalized JSON Lines events.

No network access or third-party libraries are required.
"""
import argparse
import json
from collections import defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path
from dataclasses import dataclass


@dataclass(frozen=True)
class Event:
    id: str
    timestamp: datetime
    host: str
    user: str
    source_ip: str
    action: str


def load_events(path):
    events = []
    seen = set()
    with Path(path).open(encoding="utf-8") as file:
        for line_number, line in enumerate(file, 1):
            if not line.strip():
                continue
            try:
                raw = json.loads(line)
                timestamp = datetime.fromisoformat(raw["timestamp"].replace("Z", "+00:00"))
                if timestamp.tzinfo is None:
                    raise ValueError("timestamp must include a timezone")
                event = Event(raw["id"], timestamp, raw["host"], raw["user"],
                              raw["source_ip"], raw["action"])
                if not all(isinstance(v, str) and v for v in
                           (event.id, event.host, event.user, event.source_ip, event.action)):
                    raise ValueError("empty or non-string field")
                if event.id in seen:
                    raise ValueError("duplicate event ID")
                if event.action not in {"failed_login", "successful_login", "privileged_group_add"}:
                    raise ValueError("unsupported action")
                seen.add(event.id)
                events.append(event)
            except (KeyError, TypeError, ValueError, AttributeError) as exc:
                raise ValueError(f"{path}:{line_number}: {exc}") from exc
    return sorted(events, key=lambda event: (event.timestamp, event.id))


def detect(events, rules):
    """Emit one threshold alert per continuing window; re-arm below threshold."""
    by_target = defaultdict(deque)
    by_source = defaultdict(deque)
    fired = set()
    alerts = []

    def emit(rule, event, evidence, key):
        ids = [item.id for item in evidence]
        alerts.append({
            "rule_id": rule,
            "severity": rules[rule]["severity"],
            "title": rules[rule]["title"],
            "timestamp": event.timestamp.isoformat(),
            "host": event.host,
            "user": event.user,
            "source_ip": event.source_ip,
            "group": list(key),
            "evidence_ids": ids,
            "event_count": len(ids),
        })

    def expire(queue, now, seconds):
        while queue and queue[0].timestamp < now - timedelta(seconds=seconds):
            queue.popleft()

    failure = rules["AUTH-001"]
    spray = rules["AUTH-002"]
    success = rules["AUTH-003"]
    for event in sorted(events, key=lambda item: (item.timestamp, item.id)):
        target = (event.source_ip, event.host, event.user.casefold())
        source = (event.source_ip,)
        target_queue = by_target[target]
        source_queue = by_source[source]
        expire(target_queue, event.timestamp, max(failure["window_seconds"], success["window_seconds"]))
        expire(source_queue, event.timestamp, spray["window_seconds"])
        recent = [item for item in target_queue
                  if item.timestamp >= event.timestamp - timedelta(seconds=failure["window_seconds"])]
        unique_users = {item.user.casefold() for item in source_queue}
        if len(recent) < failure["threshold"]:
            fired.discard(("AUTH-001", target))
        if len(unique_users) < spray["threshold"]:
            fired.discard(("AUTH-002", source))

        if event.action == "failed_login":
            target_queue.append(event)
            source_queue.append(event)
            recent.append(event)
            unique_users.add(event.user.casefold())
            if len(recent) >= failure["threshold"] and ("AUTH-001", target) not in fired:
                emit("AUTH-001", event, recent, target)
                fired.add(("AUTH-001", target))
            if len(unique_users) >= spray["threshold"] and ("AUTH-002", source) not in fired:
                emit("AUTH-002", event, list(source_queue), source)
                fired.add(("AUTH-002", source))
        elif event.action == "successful_login":
            failures = [item for item in target_queue
                        if item.timestamp >= event.timestamp - timedelta(seconds=success["window_seconds"])]
            if len(failures) >= success["threshold"]:
                emit("AUTH-003", event, failures + [event], target)
            # A success closes the prior login-attempt sequence for this target.
            target_queue.clear()
            fired.discard(("AUTH-001", target))
        elif event.action == "privileged_group_add":
            emit("AUTH-004", event, [event], (event.host, event.user.casefold()))
    return alerts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("events", type=Path)
    parser.add_argument("--rules", type=Path, default=Path(__file__).with_name("rules.json"))
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    try:
        rules = json.loads(args.rules.read_text(encoding="utf-8"))
        alerts = detect(load_events(args.events), rules)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
    result = json.dumps(alerts, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result, encoding="utf-8")
        print(f"{len(alerts)} alerts written to {args.output}")
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
