#!/usr/bin/env python3
"""confirm-ledger.py — list every [CONFIRM] marker in one or more artifacts (L4).

    python3 scripts/confirm-ledger.py FILE_OR_DIR... [--include-handoff]
    → a Markdown table: Artifact · Line · Marker · Section · Blocking
      exit 0 (markers or not) · 2 usage

Blocking means the marker sits in a table cell under an owner, date or dependency column.
Those rows come first. The `## Handoff` section repeats markers by design, so it is left
out unless --include-handoff is given. Read-only; it judges nothing about the content.
"""

import argparse
import bisect
import re
import sys
from pathlib import Path

MARKER = re.compile(r"\[CONFIRM(?::[^\]]*)?\]")
BLOCKING = re.compile(r"owner|date|needed|\bby\b|depend|blocks|since|decider|window", re.I)


def _cells(line: str) -> list:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def ledger(text: str, include_handoff: bool = False) -> list:
    """(line number, marker, section, blocking) for every marker, in document order."""
    lines = text.splitlines(keepends=True)
    section, header, info, starts, at = "(top)", None, [], [], 0
    for line in lines:
        s = line.strip()
        if s.startswith("#"):
            section = s.lstrip("#").strip()
        if not s.startswith("|"):
            header = None
        elif header is None:
            header = _cells(s)
        info.append((section, header))
        starts.append(at)
        at += len(line)
    out = []
    joined = "".join(lines)
    for m in MARKER.finditer(joined):  # over the whole text: a marker may wrap onto the next line
        i = bisect.bisect_right(starts, m.start()) - 1
        section, header = info[i]
        if section == "Handoff" and not include_handoff:
            continue
        blocking = False
        if header is not None:
            col = joined[starts[i]:m.start()].strip().lstrip("|").count("|")
            blocking = col < len(header) and bool(BLOCKING.search(header[col]))
        out.append((i + 1, " ".join(m.group(0).split()), section, blocking))
    return out


def files(paths: list) -> list:
    found = []
    for p in map(Path, paths):
        if p.is_dir():
            found += sorted(p.rglob("*.md"))
        elif p.is_file():
            found.append(p)
        else:
            raise SystemExit(f"confirm-ledger: no such file or directory {p}")
    return found


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--include-handoff", action="store_true", help="also list the Handoff section's repeats")
    a = ap.parse_args(argv)
    rows = []
    for f in files(a.paths):
        rows += [(str(f), *r) for r in ledger(f.read_text(encoding="utf-8"), a.include_handoff)]
    rows.sort(key=lambda r: not r[4])  # stable: blocking first, then document order
    print("| Artifact | Line | Marker | Section | Blocking |")
    print("|---|---|---|---|---|")
    for path, line, marker, section, blocking in rows:
        print(f"| {path} | {line} | {marker.replace('|', '/')} | {section.replace('|', '/')} | {'yes' if blocking else 'no'} |")
    print(f"\n{len(rows)} marker(s), {sum(r[4] for r in rows)} blocking.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
