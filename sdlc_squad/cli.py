"""`sdlc-squad` — print the kit path and the per-session load order, or assemble one
skill's full session load.

The kit is Markdown you paste into an AI chat; this command only tells you where the
files are (and can print them concatenated for a one-paste load).

Verbs (docs/0.1.3-plans/04-distribution.md U2, U11; usage/CLI.md):

    sdlc-squad list [--role R]                     roles and skills, with status
    sdlc-squad prompt --role R --skill S [--org my-org.md] [--out FILE]
    sdlc-squad init [DIR]                          my-org.md template + output/ folder
    sdlc-squad pack PATH... [--max-lines N] [--out FILE] [--allow-findings]

Everything is local: no network, no telemetry.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import KIT, LOAD_ORDER, __version__, frontmatter
from . import pack as packer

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


GLOSSARY = LOAD_ORDER[1]  # shared/glossary-and-org.md — the slot --org fills
EXAMPLE_GLOSSARY = "glossary-and-org.EXAMPLE.md"


class BadOrgFile(ValueError):
    """An --org value the load refuses (missing, or the shipped EXAMPLE file)."""


class InitRefused(ValueError):
    """An init target inside the kit itself."""


def check_org(org: Path) -> None:
    """--org must be the user's own filled file: it exists and is never the EXAMPLE."""
    if org.name == EXAMPLE_GLOSSARY:
        raise BadOrgFile(f"{org}: the EXAMPLE glossary is never loaded; pass your own my-org.md")
    if not org.is_file():
        raise BadOrgFile(f"{org}: no such file (create one with `sdlc-squad init`)")


def session_parts(role: str, skill: str, root: Path | None = None,
                  org: Path | None = None) -> list[tuple[str, str]]:
    """(label, body) for every file in the load, in order.

    With ``org``, the user's my-org.md takes the glossary's place (step 2) — the
    template is not loaded alongside it.
    """
    root = root or kit_root()
    if org is not None:
        check_org(org)
    parts = []
    for path in load_order_paths(role, skill, root):
        rel = path.relative_to(root).as_posix()
        if org is not None and rel == GLOSSARY:
            parts.append((f"{org.name} (in place of {GLOSSARY})",
                          org.read_text(encoding="utf-8").rstrip()))
            continue
        if not path.exists():
            raise FileNotFoundError(f"missing kit file: {path}")
        parts.append((rel, path.read_text(encoding="utf-8").rstrip()))
    return parts


def assemble(role: str, skill: str, root: Path | None = None, org: Path | None = None) -> str:
    """Return one skill's full session load, concatenated in load order."""
    parts = session_parts(role, skill, root, org)
    return "\n\n---\n\n".join(f"<!-- {rel} -->\n\n{body}" for rel, body in parts) + "\n"


def _one_line(text: str, limit: int = 100) -> str:
    text = " ".join(text.split())
    first = text.split(". ")[0].rstrip(".")
    return first if len(first) <= limit else first[: limit - 1].rstrip() + "…"


def catalog(root: Path | None = None, role: str | None = None) -> list[dict[str, str]]:
    """Roles and skills from the tree: role files under roles/, skills under skills/<role>/.

    Status and description come from each file's frontmatter (a skill's status from
    ``metadata.status``); nothing is hard-coded, so a new skill appears on its own.
    """
    root = root or kit_root()
    rows = []
    for role_file in sorted((root / "roles").glob("*.md")):
        if role_file.name.startswith("_"):
            continue
        name = role_file.stem
        if role and name != role:
            continue
        rfm = frontmatter.read(role_file) or {}
        rows.append({"kind": "role", "role": name, "name": name,
                     "status": str(rfm.get("status", "[unset]")), "description": ""})
        for skill in skills_for(name, root):
            path = root / "skills" / name / skill / "SKILL.md"
            fm = frontmatter.read(path) or {}
            meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
            rows.append({"kind": "skill", "role": name, "name": f"{name}/{skill}",
                         "status": meta.get("status", "[unset]"),
                         "description": _one_line(str(fm.get("description", "")))})
    return rows


def render_list(rows: list[dict[str, str]]) -> str:
    out = []
    for r in rows:
        if r["kind"] == "role":
            out.append(f"{r['name']}  [{r['status']}]")
        else:
            out.append(f"  {r['name']}  [{r['status']}]  {r['description']}")
    skills = [r for r in rows if r["kind"] == "skill"]
    built = sum(1 for r in skills if r["status"] == "built")
    roles = sum(1 for r in rows if r["kind"] == "role")
    out.append("")
    out.append(f"{roles} role(s), {len(skills)} skill(s), {built} built")
    return "\n".join(out) + "\n"


def init(target: Path, root: Path | None = None) -> list[str]:
    """Scaffold my-org.md (a copy of the glossary template) and output/ in ``target``.

    Never overwrites: an existing my-org.md or output/ is left as it is and reported.
    Refuses a target inside the kit itself (the user's files live outside it).
    Returns the report lines.
    """
    root = (root or kit_root()).resolve()
    target = target.resolve()
    if target == root or root in target.parents:
        raise InitRefused(f"{target}: inside the kit; run init in a folder outside {root}")
    report = []
    target.mkdir(parents=True, exist_ok=True)
    org = target / "my-org.md"
    if org.exists():
        report.append(f"kept     {org} (exists; not overwritten)")
    else:
        template = (root / GLOSSARY).read_text(encoding="utf-8")
        with open(org, "x", encoding="utf-8") as fh:  # "x": fail rather than overwrite
            fh.write(template)
        report.append(f"created  {org} (copy of {GLOSSARY}; fill every [bracketed] slot)")
    out = target / "output"
    if out.exists():
        report.append(f"kept     {out}/ (exists)")
    else:
        out.mkdir()
        report.append(f"created  {out}/ (save artifacts here; keep it out of version control)")
    report.append("")
    report.append("Next: fill my-org.md, then")
    report.append(f"  sdlc-squad prompt --role <role> --skill <skill> --org {org} --out {out}/<skill>-prompt.md")
    return report


def example(role: str, skill: str, root: Path | None = None) -> str:
    """The sample prompt for one skill, from usage/prompts-<role>.md (the fenced block under its heading)."""
    root = root or kit_root()
    book = root / "usage" / f"prompts-{role}.md"
    lines = book.read_text(encoding="utf-8").splitlines()
    start = next((i for i, l in enumerate(lines)
                  if l.startswith("## ") and (f" {skill} " in l + " " or l.rstrip().endswith(skill))), None)
    if start is None:
        raise UnknownSkill(f"no sample prompt for {role}/{skill} in {book.name}")
    fence = [i for i in range(start + 1, len(lines)) if lines[i].startswith("```")][:2]
    if len(fence) < 2:
        raise UnknownSkill(f"no sample prompt for {role}/{skill} in {book.name}")
    return "\n".join(lines[fence[0] + 1:fence[1]]) + "\n"


def _write_or_print(text: str, out: str | None) -> None:
    if out:
        path = Path(out)
        if path.exists():
            raise FileExistsError(f"{path}: exists; not overwritten (choose another --out)")
        with open(path, "x", encoding="utf-8") as fh:
            fh.write(text)
        print(f"sdlc-squad: wrote {path}", file=sys.stderr)
    else:
        sys.stdout.write(text)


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
    print("One paste per session: sdlc-squad prompt --role <role> --skill <skill> [--org my-org.md]")
    print("All skills and their status: sdlc-squad list · Set up my-org.md: sdlc-squad init")
    print("Guide: usage/USER-GUIDE.md · Extend/customize: docs/EXTENDING.md")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="sdlc-squad")
    parser.add_argument("--version", action="version", version=f"sdlc-squad {__version__}")
    sub = parser.add_subparsers(dest="cmd")

    prompt = sub.add_parser("prompt", help="print one skill's full session load, concatenated")
    prompt.add_argument("--role", required=True, choices=ROLES)
    prompt.add_argument("--skill", required=True, help="a skill folder under skills/<role>/")
    prompt.add_argument("--org", metavar="MY-ORG.md",
                        help="your filled my-org.md, loaded in place of shared/glossary-and-org.md")
    prompt.add_argument("--out", metavar="FILE", help="write the load to FILE (never overwrites)")
    prompt.add_argument("--example", action="store_true",
                        help="append the skill's fictional sample input, so one paste runs a trial")

    ex = sub.add_parser("example", help="print one skill's sample prompt (fictional input) to paste after the load")
    ex.add_argument("--role", required=True, choices=ROLES)
    ex.add_argument("--skill", required=True, help="a skill folder under skills/<role>/")

    lst = sub.add_parser("list", help="list roles and skills with their status")
    lst.add_argument("--role", choices=ROLES)

    ini = sub.add_parser("init", help="create my-org.md (template copy) and output/ in DIR")
    ini.add_argument("dir", nargs="?", default=".", metavar="DIR")

    pk = sub.add_parser("pack", help="pack local code files for an SDE session, secret scan first")
    pk.add_argument("paths", nargs="+", metavar="PATH")
    pk.add_argument("--max-lines", type=int, metavar="N", help="show at most N lines per file")
    pk.add_argument("--out", metavar="FILE", help="write the pack to FILE (never overwrites)")
    pk.add_argument("--allow-findings", action="store_true",
                    help="emit even when the secret scan finds secret-shaped strings")

    args = parser.parse_args(argv)

    try:
        if args.cmd == "prompt":
            validate_skill(args.role, args.skill)
            org = Path(args.org) if args.org else None
            text = assemble(args.role, args.skill, org=org)
            if args.example:
                sample = "\n".join(l for l in example(args.role, args.skill).splitlines()
                                    if not l.strip().startswith("[PASTE"))
                text += "\n\n---\n\n" + sample.strip() + "\n"
            _write_or_print(text, args.out)
            hint = ("paste it into your chat; the sample request is at the end." if args.example else
                    f"paste it into your chat, then your own input (or try: sdlc-squad example --role {args.role} --skill {args.skill}).")
            print(f"sdlc-squad: load ready ({len(text.splitlines())} lines) — {hint}", file=sys.stderr)
            return 0
        if args.cmd == "example":
            validate_skill(args.role, args.skill)
            sys.stdout.write(example(args.role, args.skill))
            return 0
        if args.cmd == "list":
            sys.stdout.write(render_list(catalog(role=args.role)))
            return 0
        if args.cmd == "init":
            print("\n".join(init(Path(args.dir))))
            return 0
        if args.cmd == "pack":
            text, notes = packer.pack(args.paths, args.max_lines, args.allow_findings)
            for note in notes:
                print(f"sdlc-squad pack: {note}", file=sys.stderr)
            _write_or_print(text, args.out)
            return 0
    except (UnknownSkill, BadOrgFile, InitRefused, OSError, UnicodeDecodeError, packer.PackError) as exc:
        print(f"sdlc-squad: {exc}", file=sys.stderr)
        return 2

    return _default()


if __name__ == "__main__":
    raise SystemExit(main())
