#!/usr/bin/env python3
"""roadmap-to-ics.py — a program roadmap's milestones as an .ics calendar (U12).

    python3 scripts/roadmap-to-ics.py ROADMAP.md [--out FILE.ics] [--fixture]
    → one all-day VEVENT per MS-n row whose Target is a real ISO date (YYYY-MM-DD);
      skipped rows are listed on stderr.      exit 0 ok · 1 refused · 2 usage

- Reads the `## Milestones` table of a program-roadmap artifact
  (shared/output-schemas/program-roadmap.md).
- A Target that is `[CONFIRM ...]`, or anything other than a bare valid ISO date, is
  skipped and listed. It is never given a date.
- Output is deterministic: UIDs come from the milestone ID, the target and the initiative
  title; DTSTAMP is the artifact's `Last updated` date when it is ISO, else 19700101.
- Offline. You import the file into your calendar yourself.
--fixture reads the `## Expected artifact` section of a fixture file.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

ISO = re.compile(r"\d{4}-\d{2}-\d{2}")
HEADER = ("id", "milestone", "target", "owning team", "definition of done", "source")


class Refused(ValueError):
    """A roadmap the script will not turn into a calendar."""


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def milestones(text: str) -> list[dict[str, str]]:
    lines = text.splitlines()
    for i in range(len(lines) - 1):
        if lines[i].strip().startswith("|"):
            head = tuple(c.replace("*", "").strip().lower() for c in _cells(lines[i]))
            if head == HEADER:
                rows = []
                for l in lines[i + 2:]:
                    if not l.strip().startswith("|"):
                        break
                    cells = _cells(l)
                    if len(cells) != len(HEADER):
                        raise Refused(f"milestone row has {len(cells)} cells, header has {len(HEADER)}: {l.strip()}")
                    rows.append(dict(zip(HEADER, cells)))
                return rows
    raise Refused("no Milestones table (| ID | Milestone | Target | Owning team | Definition of done | Source |)")


def _date(cell: str) -> dt.date | None:
    cell = cell.strip()
    if not ISO.fullmatch(cell):
        return None
    try:
        return dt.date.fromisoformat(cell)
    except ValueError:
        return None


def _escape(text: str) -> str:
    return (text.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")
            .replace("\n", "\\n"))


def _fold(line: str) -> str:
    """RFC 5545 line folding: at most 75 octets per line, continuation lines start with a space."""
    out, cur = [], b""
    for ch in line:
        b = ch.encode("utf-8")
        if len(cur) + len(b) > (75 if not out else 74):
            out.append(cur.decode("utf-8"))
            cur = b""
        cur += b
    out.append(cur.decode("utf-8"))
    return "\r\n ".join(out)


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "roadmap"


def to_ics(text: str) -> tuple[str, list[str]]:
    """(ICS text, skipped-row notes). Raises Refused."""
    title = next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), "Program plan")
    m = re.search(r"Last updated:\s*(\d{4}-\d{2}-\d{2})", text)
    stamp_date = _date(m.group(1)) if m else None
    stamp = (stamp_date.strftime("%Y%m%d") if stamp_date else "19700101") + "T000000Z"
    rows = milestones(text)
    slug = _slug(title)

    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//sdlc-squad//roadmap-to-ics//EN",
             "CALSCALE:GREGORIAN", f"X-WR-CALNAME:{_escape(title)}"]
    skipped = []
    for r in rows:
        day = _date(r["target"])
        if day is None:
            skipped.append(f"{r['id']} {r['milestone']}: target '{r['target']}' is not an ISO date; skipped")
            continue
        desc = f"Owning team: {r['owning team']}\nDefinition of done: {r['definition of done']}\nSource: {r['source']}"
        lines += [
            "BEGIN:VEVENT",
            f"UID:{_slug(r['id'])}-{day.strftime('%Y%m%d')}@{slug}.sdlc-squad",
            f"DTSTAMP:{stamp}",
            f"DTSTART;VALUE=DATE:{day.strftime('%Y%m%d')}",
            f"DTEND;VALUE=DATE:{(day + dt.timedelta(days=1)).strftime('%Y%m%d')}",
            f"SUMMARY:{_escape(r['id'] + ' ' + r['milestone'])}",
            f"DESCRIPTION:{_escape(desc)}",
            "TRANSP:TRANSPARENT",
            "END:VEVENT",
        ]
    lines.append("END:VCALENDAR")
    return "\r\n".join(_fold(l) for l in lines) + "\r\n", skipped


def _fixture_section(text: str) -> str:
    lines = text.splitlines()
    hit = next((i for i, l in enumerate(lines) if l.strip() == "## Expected artifact"), None)
    if hit is None:
        raise SystemExit("roadmap-to-ics: no '## Expected artifact' section (is this a fixture?)")
    start = hit + 1
    end = next((i for i in range(start, len(lines)) if lines[i].strip() == "## Checks"), len(lines))
    return "\n".join(lines[start:end])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("roadmap")
    ap.add_argument("--out", help="write the .ics here (never overwrites)")
    ap.add_argument("--fixture", action="store_true", help="read a fixture's Expected artifact")
    a = ap.parse_args(argv)
    path = Path(a.roadmap)
    if not path.is_file():
        print(f"roadmap-to-ics: no such file {path}", file=sys.stderr)
        return 2
    text = path.read_text(encoding="utf-8")
    if a.fixture:
        text = _fixture_section(text)
    try:
        ics, skipped = to_ics(text)
    except Refused as exc:
        print(f"roadmap-to-ics: {exc}", file=sys.stderr)
        return 1
    if a.out:
        out = Path(a.out)
        if out.exists():
            print(f"roadmap-to-ics: {out} exists; not overwritten", file=sys.stderr)
            return 2
        with open(out, "x", encoding="utf-8", newline="") as fh:
            fh.write(ics)
        print(f"roadmap-to-ics: wrote {out}", file=sys.stderr)
    else:
        sys.stdout.write(ics)
    for note in skipped:
        print(f"roadmap-to-ics: {note}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
