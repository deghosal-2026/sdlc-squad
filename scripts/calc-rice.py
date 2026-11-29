#!/usr/bin/env python3
"""calc-rice.py — RICE = Reach x Impact x Confidence / Effort, from your own numbers (L9).

    python3 scripts/calc-rice.py ASKS.md      exit 0 ok · 1 refused input

ASKS.md holds one table: | Ask | Reach | Impact | Confidence | Effort |
Confidence is 80% or 0.8. A [CONFIRM] input never yields a score. With only Effort missing,
R x I x C is shown as a pre-score, as the prioritize-asks skill does. Exact decimal
arithmetic, shown to two decimals. Nothing is assumed.
"""

import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _table import first_table  # noqa: E402

COLUMNS = ("ask", "reach", "impact", "confidence", "effort")


def number(cell: str, ask: str, column: str):
    """A Decimal, or None for a [CONFIRM] / empty cell."""
    if "CONFIRM" in cell or cell in ("", "—", "-"):
        return None
    text = cell.replace(",", "")
    try:
        value = Decimal(text[:-1]) / 100 if column == "confidence" and text.endswith("%") else Decimal(text)
    except InvalidOperation:
        raise SystemExit(f"calc-rice: {ask}: {column} '{cell}' is not a number")
    if not value.is_finite():
        raise SystemExit(f"calc-rice: {ask}: {column} '{cell}' is not a number")
    if value < 0 or (column == "confidence" and value > 1) or (column == "effort" and value == 0):
        raise SystemExit(f"calc-rice: {ask}: {column} '{cell}' is out of range")
    return value


def scores(header, rows):
    names = [h.lower() for h in header]
    missing = [c for c in COLUMNS if c not in names]
    if missing:
        raise SystemExit(f"calc-rice: missing column(s): {', '.join(missing)}")
    out = []
    for row in rows:
        cell = {c: row[names.index(c)] for c in COLUMNS}
        r, i, c, e = (number(cell[k], cell["ask"], k) for k in COLUMNS[1:])
        if None in (r, i, c):
            out.append((cell["ask"], None, "[CONFIRM: reach, impact and confidence]"))
        elif e is None:
            out.append((cell["ask"], None, f"pre-score {r * i * c:.2f} [CONFIRM: SDE/SDM estimate]"))
        else:
            out.append((cell["ask"], r * i * c / e, f"{r} x {i} x {c} / {e}"))
    return sorted(out, key=lambda x: (x[1] is None, -(x[1] or 0)))  # stable for ties and CONFIRMs


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1 or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if args else 2
    print("| Ask | RICE | Arithmetic |\n|---|---|---|")
    for ask, score, how in scores(*first_table(Path(args[0]))):
        print(f"| {ask} | {'[CONFIRM: score]' if score is None else f'{score:.2f}'} | {how} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
