#!/usr/bin/env python3
"""stories-to-csv.py — the Stories table of a jira-epic-and-stories artifact as Jira CSV (U4).

    python3 scripts/stories-to-csv.py ARTIFACT.md [--out FILE.csv] [--fixture]
    → CSV on stdout (or FILE.csv), one row per story.   exit 0 ok · 1 refused · 2 usage

Offline transform only. It never calls Jira: you upload the CSV in Jira's importer and
map the columns yourself (shared/destinations/jira.md, section 2).

- **L1 first.** The artifact is linted with scripts/lint-artifact.py
  (`--skill pmt/slice-mvp-and-stories`); any finding refuses the export, so a malformed
  table is never exported.
- **Stories only.** A row whose Type is not `Story` is refused (the schema's Rules).
- **Columns:** `Summary`, `Issue Type` (from the schema's Type), `Priority`, `Size`,
  `Dependencies`, `Serves`, `Story ID`, `Description`. Description is the story block's
  Description and Acceptance criteria. Values are copied, never mapped or invented:
  `[CONFIRM: ...]` cells stay literal and are counted on stderr. Put your instance's own
  priority names in the artifact before exporting (jira.md: unmatched priorities land as
  the default).
- No `Issue Key` column: this is a create import. Never re-run it (jira.md: not idempotent).
--fixture exports the `## Expected artifact` section of a fixture file.
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = "pmt/slice-mvp-and-stories"
HEADER = ("id", "summary", "type", "priority", "size", "dependencies", "serves")
CSV_COLUMNS = ["Summary", "Issue Type", "Priority", "Size", "Dependencies", "Serves",
               "Story ID", "Description"]


class Refused(ValueError):
    """An artifact the exporter will not turn into CSV."""


def _linter():
    spec = importlib.util.spec_from_file_location("lint_artifact", ROOT / "scripts/lint-artifact.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def stories_table(text: str) -> list[dict[str, str]]:
    lines = text.splitlines()
    for i in range(len(lines) - 1):
        if not lines[i].strip().startswith("|"):
            continue
        head = tuple(c.replace("*", "").strip().lower() for c in _cells(lines[i]))
        if head == HEADER:
            rows = []
            for l in lines[i + 2:]:
                if not l.strip().startswith("|"):
                    break
                rows.append(dict(zip(HEADER, _cells(l))))
            return rows
    raise Refused("no Stories table (| ID | Summary | Type | Priority | Size | Dependencies | Serves |)")


def story_blocks(text: str) -> dict[str, str]:
    """US-n -> its block's Description + Acceptance criteria, as plain text."""
    blocks: dict[str, str] = {}
    current, buf = None, []
    for line in text.splitlines() + ["## end"]:
        m = re.match(r"###\s+(US-\d+)\b", line)
        if m or line.startswith("## ") or (line.startswith("### ") and current):
            if current:
                blocks[current] = "\n".join(buf).strip()
            current, buf = (m.group(1), []) if m else (None, [])
            continue
        if current:
            if line.startswith("**Dependencies:**"):
                blocks[current] = "\n".join(buf).strip()
                current, buf = None, []
                continue
            line = line.replace("**", "")
            buf.append(line[len("Description:"):].lstrip() if line.startswith("Description:") else line)
    return blocks


def export(text: str) -> tuple[str, int]:
    """(CSV text, number of [CONFIRM] cells exported). Raises Refused."""
    findings, _ = _linter().lint(text, SKILL)
    if findings:
        raise Refused("L1 findings; nothing exported:\n  " +
                      "\n  ".join(f"line {n}: {rule} {msg}" for n, rule, msg in findings))
    rows = stories_table(text)
    if not rows:
        raise Refused("the Stories table has no rows")
    bad = [r["id"] for r in rows if r["type"].strip().lower() != "story"]
    if bad:
        raise Refused(f"non-story rows in the Stories table: {', '.join(bad)} (an Epic goes in its own record)")
    blocks = story_blocks(text)
    missing = [r["id"] for r in rows if r["id"] not in blocks]
    if missing:
        raise Refused(f"story rows without a story block: {', '.join(missing)}")

    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(CSV_COLUMNS)
    confirms = 0
    for r in rows:
        out = [r["summary"], "Story", r["priority"], r["size"], r["dependencies"], r["serves"],
               r["id"], blocks[r["id"]]]
        confirms += sum(1 for c in out if "[CONFIRM" in c)
        w.writerow(out)
    return buf.getvalue(), confirms


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("artifact")
    ap.add_argument("--out", help="write the CSV here (never overwrites)")
    ap.add_argument("--fixture", action="store_true", help="export a fixture's Expected artifact")
    a = ap.parse_args(argv)
    path = Path(a.artifact)
    if not path.is_file():
        print(f"stories-to-csv: no such file {path}", file=sys.stderr)
        return 2
    text = path.read_text(encoding="utf-8")
    if a.fixture:
        text, _ = _linter().fixture_artifact(text)
    try:
        csv_text, confirms = export(text)
    except Refused as exc:
        print(f"stories-to-csv: {exc}", file=sys.stderr)
        return 1
    if a.out:
        out = Path(a.out)
        if out.exists():
            print(f"stories-to-csv: {out} exists; not overwritten", file=sys.stderr)
            return 2
        with open(out, "x", encoding="utf-8", newline="") as fh:
            fh.write(csv_text)
        print(f"stories-to-csv: wrote {out}", file=sys.stderr)
    else:
        sys.stdout.write(csv_text)
    if confirms:
        print(f"stories-to-csv: {confirms} cell(s) hold [CONFIRM] markers; they import as literal "
              "text — resolve them first, or fix them in Jira after", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
