#!/usr/bin/env python3
"""Parses simple auth logs and flags repeated failed logins."""
import re
from collections import Counter
from pathlib import Path

FAILED = re.compile(r"Failed password for (?:invalid user )?(\S+) from (\S+)")

def parse(path: Path) -> Counter:
    counts = Counter()
    with path.open("r", errors="replace") as fh:
        for line in fh:
            m = FAILED.search(line)
            if m:
                counts[(m.group(1), m.group(2))] += 1
    return counts

if __name__ == "__main__":
    data = Path("auth.log")
    if not data.exists():
        print("Place auth.log next to this script")
        raise SystemExit(1)
    for (user, ip), n in parse(data).most_common(10):
        if n >= 5:
            print(f"[FLAG] {user} from {ip}: {n} failures")
