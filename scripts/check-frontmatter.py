#!/usr/bin/env python3
"""check-frontmatter — validate the kit's frontmatter contract.

Usage:  python3 scripts/check-frontmatter.py [ROOT]

Roles (`roles/<role>.md`, except `_TEMPLATE.md`) keep flat kit frontmatter:
`name`, `role`, `status`, `created`; `name` matches the file stem.

Skills (`skills/<role>/<skill>/SKILL.md`) use the Agent Skills shape
(`CONVENTIONS.md` §Frontmatter):

- top-level keys only from the Agent Skills set: `name`, `description`, `license`,
  `compatibility`, `metadata`, `allowed-tools`;
- `name`: 1–64 chars, lowercase letters, digits and hyphens, equal to the folder;
- `description`: present, at most 1024 chars, and says when to use the skill
  ("Use when …");
- `metadata` holds the kit fields: `role` (equal to the role dir), `status`
  (`planned` / `in-progress` / `built`), `created` (ISO `YYYY-MM-DD`), and
  `output-schema` (an existing `shared/output-schemas/*.md` path, or `none`).

Exit 0 if clean; exit 1 otherwise, listing each violation.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT_DEFAULT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DEFAULT))

from sdlc_squad import frontmatter  # noqa: E402

STATUSES = {"planned", "in-progress", "built"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SKILL_TOP_LEVEL = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
SKILL_META_REQUIRED = ("role", "status", "created", "output-schema")


def _check_role(path: Path, rel: Path, fields: dict, problems: list[str]) -> None:
    for key in ("name", "role", "status", "created"):
        if not fields.get(key):
            problems.append(f"{rel}: missing '{key}'")
    _check_status_date(rel, fields.get("status"), fields.get("created", ""), problems)
    if fields.get("name") and fields["name"] != path.stem:
        problems.append(f"{rel}: name '{fields['name']}' != file '{path.stem}'")


def _check_status_date(rel: Path, status, created, problems: list[str]) -> None:
    if status and status not in STATUSES:
        problems.append(f"{rel}: status '{status}' not in {sorted(STATUSES)}")
    if created and not DATE_RE.match(created):
        problems.append(f"{rel}: created '{created}' is not ISO YYYY-MM-DD")


def _check_skill(path: Path, rel: Path, root: Path, fields: dict, problems: list[str]) -> None:
    for key in sorted(set(fields) - SKILL_TOP_LEVEL):
        problems.append(
            f"{rel}: top-level key '{key}' is not an Agent Skills field — move it under 'metadata:'"
        )
    name = fields.get("name", "")
    folder, role_dir = path.parent.name, path.parent.parent.name
    if not isinstance(name, str) or not name:
        problems.append(f"{rel}: missing 'name'")
    else:
        if len(name) > 64 or not NAME_RE.match(name):
            problems.append(f"{rel}: name '{name}' must be 1-64 lowercase letters, digits, hyphens")
        if name != folder:
            problems.append(f"{rel}: name '{name}' != folder '{folder}'")
    desc = fields.get("description", "")
    if not isinstance(desc, str) or not desc:
        problems.append(f"{rel}: missing 'description'")
    elif len(desc) > 1024:
        problems.append(f"{rel}: description is {len(desc)} chars (max 1024)")
    elif "Use when" not in desc and "Use at" not in desc and "Use for" not in desc:
        problems.append(f"{rel}: description must say when to use the skill ('Use when …')")

    meta = fields.get("metadata")
    if not isinstance(meta, dict):
        problems.append(f"{rel}: missing 'metadata:' map (role, status, created, output-schema)")
        return
    for key in SKILL_META_REQUIRED:
        if not meta.get(key):
            problems.append(f"{rel}: missing 'metadata.{key}'")
    if meta.get("role") and meta["role"] != role_dir:
        problems.append(f"{rel}: metadata.role '{meta['role']}' != dir '{role_dir}'")
    _check_status_date(rel, meta.get("status"), meta.get("created", ""), problems)
    schema = meta.get("output-schema", "")
    if schema and schema != "none":
        if not schema.startswith("shared/output-schemas/") or not schema.endswith(".md"):
            problems.append(f"{rel}: metadata.output-schema '{schema}' is not a shared/output-schemas/*.md path")
        elif not (root / schema).is_file():
            problems.append(f"{rel}: metadata.output-schema '{schema}' does not exist")


def targets(root: Path):
    for path in sorted((root / "roles").glob("*.md")):
        if path.name != "_TEMPLATE.md":
            yield path, "role"
    for path in sorted((root / "skills").glob("*/*/SKILL.md")):
        yield path, "skill"


def check(root: Path) -> list[str]:
    problems: list[str] = []
    for path, kind in targets(root):
        rel = path.relative_to(root)
        fields = frontmatter.read(path)
        if fields is None:
            problems.append(f"{rel}: missing frontmatter block (it must start on line 1)")
            continue
        if kind == "role":
            _check_role(path, rel, fields, problems)
        else:
            _check_skill(path, rel, root, fields, problems)
    return problems


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    root = Path(argv[0]).resolve() if argv else ROOT_DEFAULT
    if not (root / "roles").is_dir() and not (root / "skills").is_dir():
        print(f"check-frontmatter: no roles/ or skills/ under {root}")
        return 1
    problems = check(root)
    if problems:
        print(f"check-frontmatter: {len(problems)} violation(s):")
        for problem in problems:
            print("  " + problem)
        return 1
    print("check-frontmatter: roles/ and skills/ frontmatter valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
