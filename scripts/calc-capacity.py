#!/usr/bin/env python3
"""calc-capacity.py — per-engineer net focus days and the team total, every step shown (L9).

    python3 scripts/calc-capacity.py ROSTER.md [--hours-per-day H]
    → the sprint-plan-and-capacity Capacity table, the team sum written out, and one
      arithmetic line per engineer.          exit 0 ok · 1 refused input · 2 usage

ROSTER.md holds one Markdown table (the user's own data), one row per engineer:

    | Engineer | Sprint days | PTO days | Ceremony hours | On-call days | Support days |
    |---|---|---|---|---|---|
    | A | 10 | 0 | 12 | 0.5 | 0.5 |

- `Engineer` and `Sprint days` (or `Gross days`) are required; every other column is a
  deduction. Accepted deductions: PTO, Ceremony (or Meetings), On-call, Support (or Toil),
  each in `days` or `hours` as its header says. Ceremony hours are the sprint's total.
- Hours become days only with the user's own --hours-per-day; an hours column without it
  is refused (shared/output-schemas/sprint-plan-and-capacity.md, Rules).
- A `[CONFIRM ...]` cell never yields a number: that engineer's net and the team total
  print as `[CONFIRM: ...]`.
- Exact decimal arithmetic; no rounding. Nothing is assumed or averaged.

The model quotes this table; the script computes it (docs/0.1.3-plans/02-enforcement.md L9).
"""

from __future__ import annotations

import argparse
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

# canonical deduction -> accepted header stems
DEDUCTIONS = {
    "pto": ("pto",),
    "ceremony": ("ceremony", "ceremonies", "meetings", "meetings & ceremonies"),
    "on-call": ("on-call", "oncall", "on call"),
    "support": ("support", "toil", "support / toil"),
}
GROSS = ("sprint days", "gross days", "gross")
UNIT = re.compile(r"\s*\(?\b(days?|hours?|hrs?|h|d)\b\)?\s*$", re.I)


class Refused(ValueError):
    """Input the calculator will not compute from."""


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def read_table(text: str) -> tuple[list[str], list[list[str]]]:
    lines = [l for l in text.splitlines()]
    for i in range(len(lines) - 1):
        if lines[i].strip().startswith("|") and re.fullmatch(r"\|?[\s:\-|]+\|?", lines[i + 1].strip()):
            header = _cells(lines[i])
            rows = []
            for l in lines[i + 2:]:
                if not l.strip().startswith("|"):
                    break
                rows.append(_cells(l))
            return header, rows
    raise Refused("no Markdown table found")


def _classify(header: str) -> tuple[str, str]:
    """(field, unit) for one header cell."""
    h = header.strip().lower()
    if h in ("engineer", "name", "person"):
        return "engineer", ""
    if h in GROSS:
        return "gross", "days"
    m = UNIT.search(h)
    unit = ""
    stem = h
    if m:
        unit = "hours" if m.group(1).lower().startswith("h") else "days"
        stem = h[: m.start()].strip()
    for field, stems in DEDUCTIONS.items():
        if stem in stems:
            if not unit:
                raise Refused(f"column '{header}': say its unit, days or hours")
            return field, unit
    raise Refused(f"column '{header}': not a known capacity input")


def _num(cell: str) -> Decimal | None:
    """The cell as a Decimal; None for a [CONFIRM] cell. Anything else is refused."""
    if "[CONFIRM" in cell.upper():
        return None
    try:
        value = Decimal(cell)
    except InvalidOperation:
        raise Refused(f"'{cell}' is not a number (use [CONFIRM: ...] for an unknown)") from None
    if not value.is_finite() or abs(value) > 10**6:
        raise Refused(f"'{cell}' is not a usable number")
    if value < 0:
        raise Refused(f"'{cell}' is negative")
    return value


def fmt_in(d: Decimal) -> str:
    """An input as the user wrote it, without trailing zeros (10, 0.5, 1.5)."""
    s = format(d.normalize(), "f")
    return s


def fmt_out(d: Decimal) -> str:
    """A computed day count: at least one decimal (7.5, 8.0), never rounded."""
    s = format(d.normalize(), "f")
    return s if "." in s else s + ".0"


def compute(text: str, hours_per_day: Decimal | None) -> dict:
    header, rows = read_table(text)
    fields = [_classify(h) for h in header]
    names = [f for f, _ in fields]
    if "engineer" not in names or "gross" not in names:
        raise Refused("the table needs an Engineer column and a Sprint days (or Gross days) column")
    if any(u == "hours" for _, u in fields) and hours_per_day is None:
        raise Refused("an hours column needs your own --hours-per-day (never assumed)")
    if hours_per_day is not None and hours_per_day <= 0:
        raise Refused("--hours-per-day must be positive")

    people = []
    for row in rows:
        if len(row) != len(header):
            raise Refused(f"row '{' | '.join(row)}' has {len(row)} cells, header has {len(header)}")
        p = {"engineer": "", "gross": None, "confirm": [], "ded": {k: [] for k in DEDUCTIONS}}
        for (field, unit), cell, head in zip(fields, row, header):
            if field == "engineer":
                p["engineer"] = cell
                continue
            value = _num(cell)
            if value is None:
                p["confirm"].append(head)
                continue
            if field == "gross":
                p["gross"] = value
                continue
            if unit == "hours":
                days = value / hours_per_day
                note = f"{fmt_in(value)} h ÷ {fmt_in(hours_per_day)} h"
            else:
                days, note = value, ""
            p["ded"][field].append((days, note))
        p["net"] = None
        if not p["confirm"]:
            total_ded = sum((d for v in p["ded"].values() for d, _ in v), Decimal(0))
            p["net"] = p["gross"] - total_ded
            if p["net"] < 0:
                raise Refused(f"{p['engineer']}: deductions exceed sprint days")
        people.append(p)
    if not people:
        raise Refused("the table has no engineer rows")
    return {"people": people}


def _ded_cell(items: list[tuple[Decimal, str]], label: str = "") -> str:
    if not items:
        return "0"
    parts = []
    for days, note in items:
        s = fmt_in(days) + (f" ({note})" if note else "")
        parts.append(f"{s} {label}".strip())
    return " + ".join(parts)


def render(result: dict) -> str:
    out = ["## Capacity",
           "| Engineer | Gross days | − PTO | − Meetings & ceremonies | − On-call / support / toil | = Net focus days |",
           "|---|---|---|---|---|---|"]
    for p in result["people"]:
        d = p["ded"]
        oncall = [(x, n) for x, n in d["on-call"] if x]
        support = [(x, n) for x, n in d["support"] if x]
        third = " + ".join(filter(None, [_ded_cell(oncall, "on-call") if oncall else "",
                                         _ded_cell(support, "support") if support else ""])) or "0"
        net = fmt_out(p["net"]) if p["net"] is not None else \
            f"[CONFIRM: {', '.join(p['confirm'])} for {p['engineer']}]"
        gross = fmt_in(p["gross"]) if p["gross"] is not None else "[CONFIRM: sprint days]"
        out.append(f"| {p['engineer']} | {gross} | {_ded_cell(d['pto'])} | {_ded_cell(d['ceremony'])} | {third} | {net} |")
    out.append("")
    unknown = [p["engineer"] for p in result["people"] if p["net"] is None]
    if unknown:
        out.append(f"Team net focus: [CONFIRM: team net focus — inputs missing for {', '.join(unknown)}] days.")
    else:
        nets = [p["net"] for p in result["people"]]
        out.append(f"Team net focus: {' + '.join(fmt_out(n) for n in nets)} = {fmt_out(sum(nets, Decimal(0)))} days.")
    out.append("")
    out.append("Arithmetic:")
    for p in result["people"]:
        if p["net"] is None:
            out.append(f"- {p['engineer']}: not computed — [CONFIRM] in {', '.join(p['confirm'])}")
            continue
        steps = [fmt_in(days) for v in p["ded"].values() for days, _ in v]
        chain = " − ".join([fmt_in(p["gross"])] + steps)
        out.append(f"- {p['engineer']}: {chain} = {fmt_out(p['net'])}")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("roster", help="a Markdown file holding the roster table")
    ap.add_argument("--hours-per-day", help="your team's focus hours per day (needed for hours columns)")
    a = ap.parse_args(argv)
    path = Path(a.roster)
    if not path.is_file():
        print(f"calc-capacity: no such file {path}", file=sys.stderr)
        return 2
    try:
        hpd = Decimal(a.hours_per_day) if a.hours_per_day is not None else None
    except InvalidOperation:
        print(f"calc-capacity: --hours-per-day '{a.hours_per_day}' is not a number", file=sys.stderr)
        return 2
    try:
        sys.stdout.write(render(compute(path.read_text(encoding="utf-8"), hpd)))
    except Refused as exc:
        print(f"calc-capacity: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
