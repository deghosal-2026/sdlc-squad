#!/usr/bin/env python3
"""calc-throughput.py — what the team finished in past sprints, from its own export (L14).

    python3 scripts/calc-throughput.py HISTORY.md      exit 0 ok · 1 refused input

HISTORY.md holds one table: | Sprint | Committed (days) | Done (days) |
Both columns must use the same unit, given in the header. Shows each sprint, then the median
and range of Done and the carry-over rate (not done / committed, all sprints together).
Under 3 sprints it shows the data and summarises nothing. It never forecasts.
"""

import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path
from statistics import median

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _table import first_table  # noqa: E402


def read(header, rows):
    names = [h.lower() for h in header]
    columns = {}
    for want in ("committed", "done"):
        hit = [(i, h) for i, h in enumerate(names) if h.startswith(want)]
        if not hit:
            raise SystemExit(f"calc-throughput: no '{want.title()} (unit)' column")
        unit = re.search(r"\((.+?)\)", hit[0][1])
        if not unit:
            raise SystemExit(f"calc-throughput: name the unit in the header, e.g. '{want.title()} (days)'")
        columns[want] = (hit[0][0], unit.group(1).strip())
    if columns["committed"][1] != columns["done"][1]:
        raise SystemExit(f"calc-throughput: mixed scales ({columns['committed'][1]} and {columns['done'][1]})")
    out = []
    for row in rows:
        try:
            committed, done = (Decimal(row[columns[k][0]]) for k in ("committed", "done"))
        except InvalidOperation:
            raise SystemExit(f"calc-throughput: {row[0]}: not a plain number in the {columns['done'][1]} columns")
        if not (committed.is_finite() and done.is_finite()) or committed < 0 or done < 0:
            raise SystemExit(f"calc-throughput: {row[0]}: numbers must be finite and not negative")
        out.append((row[0], committed, done))
    return out, columns["done"][1]


def summary(history, unit):
    lines = [f"- {name}: done {done} of {committed} {unit} committed" for name, committed, done in history]
    if len(history) < 3:
        return lines + [f"Too little history to summarise ({len(history)} sprint(s); 3 needed)."]
    done = [d for _, _, d in history]
    committed = sum(c for _, c, _ in history)
    lines.append(f"Done per sprint: median {median(done)} {unit}, range {min(done)} to {max(done)} "
                 f"({len(history)} sprints).")
    if committed:
        left = committed - sum(done)
        lines.append(f"Carry-over: ({committed} - {sum(done)}) / {committed} = {left / committed:.1%}")
    return lines


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1 or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if args else 2
    print("\n".join(summary(*read(*first_table(Path(args[0]))))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
