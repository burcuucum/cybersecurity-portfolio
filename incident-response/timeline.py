"""Create an evidence-linked timeline for one host and its user."""
import argparse
import csv
from datetime import datetime
from pathlib import Path

def timeline(path, host, user):
    with Path(path).open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    selected = [r for r in rows if r["host"] == host or r["user"] == user]
    return sorted(selected, key=lambda row: datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00")))

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("--host", required=True)
    p.add_argument("--user", required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    rows = timeline(args.input, args.host, args.user)
    with args.output.open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow(["timestamp","event_id","source","host","user","event","indicator","detail"])
        writer.writerows([r[k] for k in ("timestamp","event_id","source","host","user","event","indicator","detail")] for r in rows)
    print(f"Selected {len(rows)} events")

if __name__ == "__main__":
    main()
