#!/usr/bin/env python3
"""lint-artifact.py — shape and discipline checks for one kit artifact (L1).

    python3 scripts/lint-artifact.py ARTIFACT.md --skill ROLE/SKILL [--fixture] [--quiet]
    → ARTIFACT.md:LINE: RULE-ID message        exit 0 clean · 1 findings · 2 usage

--skill names the skill that produced the artifact; its bound schema (or, for a skill with
none, its Output skeleton) supplies the allowed table headers. --fixture lints the
`## Expected artifact` section of a fixture file instead of a whole reply.

The linter checks shape and discipline only. It cannot judge quality or truth: it does not
know whether a quoted path exists or a number is right. Rules:

  U-START    the reply's first non-blank line is the artifact's `#` title (Reply shape 1)
  U-IMPORT   the reply ends with its `## Import target` block, nothing after it (Reply shape 2)
  U-STAMP    the second line is `Kit X · Skill role/skill · Schema name@X` for --skill (Reply shape 9);
             an artifact stamped older than the schema gets a note, not a finding (L11)
  U-HTML     no HTML tags
  U-EMOJI    no emoji
  U-TABLE    every table has an alignment row and a constant column count
  U-HEADER   every table header equals a header in the bound schema or Output skeleton
  U-DATE     dates are ISO YYYY-MM-DD (no 12/14/2026, 14.12.2026, "Dec 14")
  U-ID       registered prefixes are hyphenated (R-1, never R1); no ID minted twice in a table
  U-OWNER    Owner cells hold a name or [CONFIRM: ...], never a bare role title
  U-CONFIRM  [CONFIRM] markers are well formed; the count is reported (zero is a warning)
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sdlc_squad import frontmatter  # noqa: E402

ROLE_TITLES = {"pm", "pmt", "tpm", "sdm", "sde", "uxd", "sre", "sec", "dat", "the sde",
               "the pm", "the tpm", "the sdm", "engineering", "eng", "the team", "team",
               "product", "security", "design", "data"}
HTML = re.compile(r"</?(div|span|br|p|table|tr|td|th|details|summary|img|a|b|i|u|em|strong|sup|sub|ul|ol|li|h[1-6])\b[^>]*>", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF⭐⬆↔-↪️]")
BAD_DATE = re.compile(r"\b(\d{1,2}[/.]\d{1,2}[/.]\d{2,4}|(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.? \d{1,2}(st|nd|rd|th)?\b)")
CONFIRM_BAD = re.compile(r"\[[^\]\[]*:\s*CONFIRM\]|\[CONFIRM[^\]:\s][^\]]*\]|\[confirm:")


def registered_prefixes() -> list[str]:
    text = (ROOT / "shared/system-conventions.md").read_text(encoding="utf-8")
    block = text.split("## ID prefixes", 1)[1].split("\n## ", 1)[0]
    return sorted(set(re.findall(r"`([A-Z][A-Z0-9]*)-n`", block)), key=len, reverse=True)


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _is_align(line: str) -> bool:
    return bool(re.fullmatch(r"\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?", line.strip()))


def _norm_header(cells: list[str]) -> tuple[str, ...]:
    return tuple(re.sub(r"\s+", " ", c.replace("*", "").replace("`", "")).strip().lower() for c in cells)


def allowed_headers(skill: str) -> set[tuple[str, ...]]:
    """Header rows from the skill's Output skeleton and its bound schema."""
    path = ROOT / "skills" / skill / "SKILL.md"
    if not path.exists():
        print(f"lint-artifact: no such skill {skill}", file=sys.stderr)
        raise SystemExit(2)
    sources = [path.read_text(encoding="utf-8")]
    meta = frontmatter.skill_meta(path)
    schema = meta.get("metadata", meta).get("output-schema", "none")
    if schema and schema != "none":
        sources.append((ROOT / schema).read_text(encoding="utf-8"))
    headers = set()
    for text in sources:
        lines = text.splitlines()
        for i in range(len(lines) - 1):
            a, b = lines[i].strip(), lines[i + 1].strip()
            if a.startswith("|") and _is_align(b):
                headers.add(_norm_header(_cells(a)))
    return headers


def _header_match(got: tuple[str, ...], want: tuple[str, ...]) -> bool:
    """A skeleton cell holding a [placeholder] matches any text with the same fixed words."""
    if len(got) != len(want):
        return False
    for g, w in zip(got, want):
        if "[" in w:
            fixed = re.escape(re.sub(r"\[[^\]]*\]", "\x00", w)).replace("\x00", ".+")
            if not re.fullmatch(fixed, g):
                return False
        elif g != w:
            return False
    return True


def fixture_artifacts(text: str) -> list[tuple[str, int]]:
    """Each artifact in a fixture's Expected artifact section (split on '### Run' headings)."""
    body, start = fixture_artifact(text)
    lines = body.splitlines()
    cuts = [i for i, l in enumerate(lines) if l.startswith("### Run")]
    if not cuts:
        return [(body, start)]
    cuts.append(len(lines))
    return [("\n".join(lines[a + 1:b]), start + a + 1) for a, b in zip(cuts, cuts[1:])]


def fixture_artifact(text: str) -> tuple[str, int]:
    """The `## Expected artifact` section of a fixture, and its starting line number."""
    lines = text.splitlines()
    hit = next((i for i, l in enumerate(lines) if l.strip() == "## Expected artifact"), None)
    if hit is None:
        print("lint-artifact: no '## Expected artifact' section (is this a fixture?)", file=sys.stderr)
        raise SystemExit(2)
    start = hit + 1
    end = next(i for i in range(start, len(lines)) if lines[i].strip() == "## Checks")
    return "\n".join(lines[start:end]), start


STAMP = re.compile(r"^Kit (\d+\.\d+\.\d+) · Skill ([a-z]+/[a-z0-9-]+) · Schema (none|[a-z0-9-]+@\d+\.\d+\.\d+)$")


def schema_stamp(skill: str) -> tuple[str, str]:
    """(schema name or 'none', its Version) for a skill."""
    meta = frontmatter.skill_meta(ROOT / "skills" / skill / "SKILL.md")
    meta = meta.get("metadata", meta)
    schema = meta.get("output-schema", "none")
    if schema == "none":
        return "none", ""
    found = re.search(r"^Version: (\d+\.\d+\.\d+)$", (ROOT / schema).read_text(encoding="utf-8"), re.M)
    return Path(schema).stem, found.group(1) if found else ""


def stamp_check(lines: list[str], skill: str) -> tuple[int, str, bool]:
    """(line index, message or '', whether the message is only a note)."""
    nonblank = [(i, l.strip()) for i, l in enumerate(lines) if l.strip()]
    if len(nonblank) < 2:
        return 0, "no stamp line", False
    i, line = nonblank[1]
    m = STAMP.match(line)
    if not m:
        return i, "second line is not the stamp `Kit X · Skill role/skill · Schema name@X`", False
    name, version = schema_stamp(skill)
    stamped, _, stamped_version = m.group(3).partition("@")
    if m.group(2) != skill or stamped != name:
        return i, f"stamp names {m.group(2)} / {stamped}, expected {skill} / {name}", False
    if version and stamped_version != version:
        as_tuple = lambda v: tuple(int(x) for x in v.split("."))
        if as_tuple(stamped_version) < as_tuple(version):
            return i, f"older schema: written to {name}@{stamped_version}, now {version}; its rules changed", True
        return i, f"stamp says {name}@{stamped_version}, the schema is {version}", False
    return i, "", False


def lint(text: str, skill: str, offset: int = 0) -> tuple[list[tuple[int, str, str]], int]:
    findings: list[tuple[int, str, str]] = []
    lines = text.splitlines()
    nonblank = [(i, l) for i, l in enumerate(lines) if l.strip()]

    def add(i: int, rule: str, msg: str) -> None:
        findings.append((i + 1 + offset, rule, msg))

    # U-START / U-IMPORT
    if not nonblank or not re.match(r"#{1,2} ", nonblank[0][1]):
        add(nonblank[0][0] if nonblank else 0, "U-START", "reply does not begin with the artifact's title heading")
    imports = [i for i, l in enumerate(lines) if l.strip().startswith("## Import target")]
    if not imports:
        add(len(lines) - 1, "U-IMPORT", "no '## Import target' block")
    else:
        last = imports[-1]
        after = [i for i in range(last + 1, len(lines)) if lines[i].startswith("#")]
        if after:
            add(after[0], "U-IMPORT", "content after the Import target block (a heading follows it)")
        tail = [l for l in lines[last + 1:] if l.strip()]
        if len(tail) > 4:
            add(last, "U-IMPORT", f"{len(tail)} lines after the Import target heading; the block is at most a target line and one 'Also:' line")

    stamp_line, message, note = stamp_check(lines, skill)
    if message and not note:
        add(stamp_line, "U-STAMP", message)

    # Line rules
    in_fence = False
    for i, l in enumerate(lines):
        if l.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if HTML.search(l):
            add(i, "U-HTML", f"HTML tag: {HTML.search(l).group(0)}")
        if EMOJI.search(l):
            add(i, "U-EMOJI", "emoji")
        m = BAD_DATE.search(l)
        if m and not in_fence:
            add(i, "U-DATE", f"non-ISO date: {m.group(0)}")
        if CONFIRM_BAD.search(l):
            add(i, "U-CONFIRM", f"malformed marker: {CONFIRM_BAD.search(l).group(0)}")
        for p in registered_prefixes():
            for m2 in re.finditer(rf"(?<![A-Za-z0-9-]){p}(\d+)\b", l):
                add(i, "U-ID", f"unhyphenated ID {p}{m2.group(1)} (write {p}-{m2.group(1)})")

    # Tables
    allowed = allowed_headers(skill)
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("|"):
            j = i
            while j < len(lines) and lines[j].strip().startswith("|"):
                j += 1
            block = lines[i:j]
            if len(block) < 2 or not _is_align(block[1]):
                add(i, "U-TABLE", "table without an alignment row")
            else:
                width = len(_cells(block[0]))
                for k, row in enumerate(block[2:], start=i + 2):
                    if len(_cells(row)) != width:
                        add(k, "U-TABLE", f"row has {len(_cells(row))} cells, header has {width}")
                header = _norm_header(_cells(block[0]))
                if allowed and not any(_header_match(header, h) for h in allowed):
                    add(i, "U-HEADER", "header not in the schema / Output skeleton: | " + " | ".join(_cells(block[0])) + " |")
                # U-ID duplicates in the first column
                seen = {}
                id_col = header[0] in ("id", "#") if header else False
                for k, row in enumerate(block[2:] if id_col else [], start=i + 2):
                    first = _cells(row)[0].replace("*", "")
                    if re.fullmatch(r"[A-Z][A-Z0-9]*-\d+", first):
                        if first in seen:
                            add(k, "U-ID", f"{first} appears twice in one table (first at line {seen[first] + 1 + offset})")
                        seen[first] = k
                # U-OWNER
                hdr = [c.lower() for c in _cells(block[0])]
                owner_cols = [c for c, h in enumerate(hdr) if re.sub(r"[*`]", "", h).strip() in ("owner", "owners", "metric owner", "mitigation owner", "emitting owner")]
                for k, row in enumerate(block[2:], start=i + 2):
                    cells = _cells(row)
                    for c in owner_cols:
                        if c < len(cells) and cells[c].replace("*", "").strip().lower() in ROLE_TITLES:
                            add(k, "U-OWNER", f"owner is a bare role title: {cells[c]}")
            i = j
        else:
            i += 1

    count = len(re.findall(r"\[CONFIRM", text))
    return findings, count


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("artifact")
    ap.add_argument("--skill", required=True, help="ROLE/SKILL that produced the artifact")
    ap.add_argument("--fixture", action="store_true", help="lint a fixture's Expected artifact")
    ap.add_argument("--quiet", action="store_true", help="no CONFIRM count line")
    a = ap.parse_args(argv)
    path = Path(a.artifact)
    if not path.exists():
        print(f"lint-artifact: no such file {path}", file=sys.stderr)
        return 2
    text = path.read_text(encoding="utf-8")
    parts = fixture_artifacts(text) if a.fixture else [(text, 0)]
    findings, count = [], 0
    for part, offset in parts:
        f, c = lint(part, a.skill, offset)
        findings += f
        count += c
    for line, rule, msg in findings:
        print(f"{path}:{line}: {rule} {msg}")
    for part, offset in parts:
        i, msg, note = stamp_check(part.splitlines(), a.skill)
        if note:
            print(f"{path}:{i + 1 + offset}: note: {msg}")
    if not a.quiet:
        note = " (warning: zero markers — right only if the input supplied everything)" if count == 0 else ""
        print(f"{path}: U-CONFIRM {count} [CONFIRM] marker(s){note}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
