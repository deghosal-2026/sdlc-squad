#!/usr/bin/env python3
"""scrub.py — check material for things to remove before you paste it into a chat (L10).

    python3 scripts/scrub.py INPUT... [--deny NAMES.txt] [--redacted OUT]
    → INPUT:LINE: rule              exit 0 nothing found · 1 findings · 2 usage

Finds secret-shaped strings, emails, phone numbers, IPv4 addresses, internal hostnames,
names you list in --deny (one per line, # for comments), and prompt-injection shapes
(instruction-like text, hidden characters). It never changes INPUT. --redacted writes a
masked copy of one input; injection shapes stay in it for you to read.

Keep the deny-list in its own file outside any chat: do not put it in my-org.md, which you
paste into sessions. A clean result is not proof the text is safe.
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sdlc_squad import scrub  # noqa: E402


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--deny", help="file of names to flag, one per line")
    ap.add_argument("--redacted", help="write a masked copy here (one input only)")
    a = ap.parse_args(argv)
    paths = [Path(p) for p in a.inputs]
    missing = [str(p) for p in paths + ([Path(a.deny)] if a.deny else []) if not p.is_file()]
    if missing:
        print(f"scrub: no such file {', '.join(missing)}", file=sys.stderr)
        return 2
    if a.redacted and (len(paths) != 1 or Path(a.redacted).exists()):
        print("scrub: --redacted needs exactly one input and an output that does not exist yet", file=sys.stderr)
        return 2
    deny = []
    if a.deny:
        lines = Path(a.deny).read_text(encoding="utf-8").splitlines()
        deny = [l.strip() for l in lines if l.strip() and not l.lstrip().startswith("#")]
    found = 0
    for path in paths:
        text = path.read_text(encoding="utf-8", errors="replace")
        for hit in scrub.scan_all(text, deny):
            print(f"{path}:{hit.line}: {hit.rule}")
            found += 1
        if a.redacted:
            Path(a.redacted).write_text(scrub.redact(text, deny), encoding="utf-8")
    print(f"scrub: {found} finding(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
