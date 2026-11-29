#!/usr/bin/env python3
"""check-kit.py — whole-kit gate checks (L5).

    python3 scripts/check-kit.py [ROOT]      exit 0 clean · 1 findings

  evidence  every `status: built` skill has tests/<role>/<skill>/fixture.md and is named in
            a run record under tests/results/
  binding   every shared/output-schemas/*.md is bound by at least one skill, or says
            "Bound by: none"
  version   every schema has a `Version: X.Y.Z` line (L11)

The other L5 checks live in tests/docs/ (RACI mirror), tests/cli/ (load order) and
tests/lint/ (fixture headers against schemas); check-frontmatter.py checks that a bound
schema path exists. "Named in a run" shows a run was recorded, not that it passed.
"""

import re
import sys
from pathlib import Path

ROOT_DEFAULT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DEFAULT))
from sdlc_squad import frontmatter  # noqa: E402


def check(root: Path) -> list:
    problems, bound = [], set()
    runs = "\n".join(p.read_text(encoding="utf-8") for p in sorted((root / "tests/results").glob("*.md")))
    for path in sorted(root.glob("skills/*/*/SKILL.md")):
        meta = frontmatter.skill_meta(path)
        meta = meta.get("metadata", meta)
        role, skill = path.parts[-3], path.parts[-2]
        bound.add(str(meta.get("output-schema", "none")))
        if meta.get("status") != "built":
            continue
        if not (root / "tests" / role / skill / "fixture.md").is_file():
            problems.append(f"evidence: {role}/{skill} is built and has no fixture")
        if not re.search(rf"(?<![a-z0-9/-]){role}/{skill}(?![a-z0-9-])", runs):
            problems.append(f"evidence: {role}/{skill} is built and no run record names it")
    for schema in sorted(root.glob("shared/output-schemas/*.md")):
        rel = schema.relative_to(root).as_posix()
        text = schema.read_text(encoding="utf-8")
        if rel not in bound and "Bound by: none" not in text:
            problems.append(f"binding: {rel} is bound by no skill")
        if not re.search(r"^Version: \d+\.\d+\.\d+$", text, re.M):
            problems.append(f"version: {rel} has no Version: line")
    return problems


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    root = Path(args[0]) if args else ROOT_DEFAULT
    if not any(root.glob("skills/*/*/SKILL.md")):
        print(f"check-kit: no skills under {root}")
        return 1
    problems = check(root)
    for p in problems:
        print(p)
    print(f"check-kit: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
