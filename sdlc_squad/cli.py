"""`sdlc-squad` — print the kit path and the per-session load order, or assemble one
skill's full session load.

The kit is Markdown you paste into an AI chat; this command only tells you where the
files are (and can print them concatenated for a one-paste load).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import KIT, LOAD_ORDER, __version__, frontmatter

ROLES = ("pmt", "tpm", "sdm", "sde", "uxd", "sre", "sec", "dat")


def kit_root() -> Path:
    """The kit on disk: the repo root in a source checkout, else the packaged copy.

    A source checkout wins even when a `make sync` build copy (sdlc_squad/kit/) is
    lying around, so `prompt` never serves a stale kit while you edit the real one.
    """
    repo = Path(__file__).resolve().parent.parent
    if (repo / "WHAT-THIS-IS.md").is_file() and (repo / "skills").is_dir():
        return repo
    return KIT


def skills_for(role: str, root: Path | None = None) -> list[str]:
    """The skill folder names under skills/<role>/ (those with a SKILL.md)."""
    root = root or kit_root()
    return sorted(p.parent.name for p in (root / "skills" / role).glob("*/SKILL.md"))


class UnknownSkill(ValueError):
    """A --skill value that is not one of the role's skill folders."""


def validate_skill(role: str, skill: str, root: Path | None = None) -> None:
    """Accept only an existing skill folder name; never a path (E10)."""
    valid = skills_for(role, root)
    if skill not in valid:
        hint = "names only, no paths; " if ("/" in skill or "\\" in skill or skill.startswith(".")) else ""
        raise UnknownSkill(
            f"unknown skill '{skill}' for role '{role}' ({hint}valid: {', '.join(valid)})"
        )


def bound_schema(role: str, skill: str, root: Path) -> str | None:
    """The skill's declared output schema (`metadata.output-schema`), or None for `none`."""
    skill_file = root / f"skills/{role}/{skill}/SKILL.md"
    if not skill_file.exists():
        return None
    schema = frontmatter.skill_meta(skill_file).get("output-schema", "none")
    return None if schema in ("", "none") else schema


def load_order_paths(role: str, skill: str, root: Path) -> list[Path]:
    """One skill's session load, in LOAD_ORDER; step 5 only when a schema is declared."""
    paths = [
        root / step.replace("<role>", role).replace("<skill>", skill)
        for step in LOAD_ORDER[:4]
    ]
    schema = bound_schema(role, skill, root)
    if schema:
        paths.append(root / schema)
    return paths


def session_parts(role: str, skill: str, root: Path | None = None) -> list[tuple[str, str]]:
    """(relative path, body) for every file in the load, in order."""
    root = root or kit_root()
    parts = []
    for path in load_order_paths(role, skill, root):
        if not path.exists():
            raise FileNotFoundError(f"missing kit file: {path}")
        parts.append((str(path.relative_to(root)), path.read_text(encoding="utf-8").rstrip()))
    return parts


def assemble(role: str, skill: str, root: Path | None = None) -> str:
    """Return one skill's full session load, concatenated in load order."""
    parts = session_parts(role, skill, root)
    return "\n\n---\n\n".join(f"<!-- {rel} -->\n\n{body}" for rel, body in parts) + "\n"


def _default() -> int:
    print(f"sdlc-squad {__version__} — kit lives at:")
    print(f"  {kit_root().resolve()}")
    print()
    print("Paste into any AI chat, in order (use your own my-org.md in place of")
    print("glossary-and-org.md — see docs/UPGRADING.md):")
    for step in LOAD_ORDER:
        suffix = "   (the skill's bound schema, when it declares one)" if "<schema>" in step else ""
        print(f"  {step}{suffix}")
    print()
    print("Roles:", ", ".join(ROLES))
    print("Paste-ready prompt for every skill: usage/prompts-<role>.md")
    print("One paste per session: sdlc-squad prompt --role <role> --skill <skill>")
    print("Guide: usage/USER-GUIDE.md · Extend/customize: docs/EXTENDING.md")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="sdlc-squad")
    parser.add_argument("--version", action="version", version=f"sdlc-squad {__version__}")
    sub = parser.add_subparsers(dest="cmd")

    prompt = sub.add_parser("prompt", help="print one skill's full session load, concatenated")
    prompt.add_argument("--role", required=True, choices=ROLES)
    prompt.add_argument("--skill", required=True, help="a skill folder under skills/<role>/")

    args = parser.parse_args(argv)

    if args.cmd == "prompt":
        try:
            validate_skill(args.role, args.skill)
            sys.stdout.write(assemble(args.role, args.skill))
        except (UnknownSkill, FileNotFoundError) as exc:
            print(f"sdlc-squad: {exc}", file=sys.stderr)
            return 2
        return 0

    return _default()


if __name__ == "__main__":
    raise SystemExit(main())
