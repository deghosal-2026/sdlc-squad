#!/usr/bin/env python3
"""calc-dates.py — sprint boundaries and business-day counts (L9).

    python3 scripts/calc-dates.py --start YYYY-MM-DD --days N [--sprints K]
        [--holidays DATE,DATE] [--check ARTIFACT.md]
    → one row per sprint.          exit 0 ok · 1 a date outside the sprints · 2 usage

--days is the sprint's length in calendar days (14 for two weeks). Business days are Monday
to Friday less your --holidays; no holiday list is assumed. --check flags every ISO date in
the artifact that falls outside the sprints listed.
"""

import argparse
import datetime as dt
import re
import sys
from pathlib import Path


def sprints(start: dt.date, days: int, count: int, holidays: set):
    out = []
    for n in range(count):
        first = start + dt.timedelta(days=n * days)
        last = first + dt.timedelta(days=days - 1)
        span = (first + dt.timedelta(days=i) for i in range(days))
        out.append((first, last, sum(1 for d in span if d.weekday() < 5 and d not in holidays)))
    return out


def outside(text: str, first: dt.date, last: dt.date):
    for n, line in enumerate(text.splitlines(), start=1):
        for found in re.findall(r"\b\d{4}-\d{2}-\d{2}\b", line):
            try:
                day = dt.date.fromisoformat(found)
            except ValueError:
                yield n, found, "not a real date"
                continue
            if not first <= day <= last:
                yield n, found, "outside the sprints"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--start", required=True, type=dt.date.fromisoformat)
    ap.add_argument("--days", required=True, type=int)
    ap.add_argument("--sprints", type=int, default=1)
    ap.add_argument("--holidays", default="")
    ap.add_argument("--check")
    a = ap.parse_args(argv)
    if a.days < 1 or a.sprints < 1 or (a.check and not Path(a.check).is_file()):
        ap.error("--days and --sprints must be positive, and --check must be a file")
    try:
        holidays = {dt.date.fromisoformat(x.strip()) for x in a.holidays.split(",") if x.strip()}
    except ValueError as exc:
        print(f"calc-dates: --holidays needs ISO dates (YYYY-MM-DD,YYYY-MM-DD): {exc}", file=sys.stderr)
        return 2
    rows = sprints(a.start, a.days, a.sprints, holidays)
    print("| Sprint | First day | Last day | Business days |\n|---|---|---|---|")
    for n, (first, last, business) in enumerate(rows, start=1):
        print(f"| {n} | {first} ({first:%a}) | {last} ({last:%a}) | {business} |")
    flagged = list(outside(Path(a.check).read_text(encoding="utf-8"), rows[0][0], rows[-1][1])) if a.check else []
    for line, found, why in flagged:
        print(f"{a.check}:{line}: {found} is {why}")
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main())
