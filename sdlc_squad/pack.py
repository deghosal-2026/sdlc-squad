"""`sdlc-squad pack` — code excerpt packer for SDE sessions (U11).

Reads only the local paths the user names, and emits:

1. the file tree of those paths;
2. each file under a ``<!-- path: ... -->`` marker, in a fence, with line numbers kept.

Rules (docs/0.1.3-plans/04-distribution.md U11):

- The secret scan (``sdlc_squad.scrub``) runs first; any finding refuses the pack unless
  ``allow_findings`` is set.
- Symlinks are never followed. A named path that is a symlink is refused; a symlink met
  while walking a named directory is skipped and reported.
- Nothing outside the named paths is read. Nothing is fetched.
"""

from __future__ import annotations

import os
from pathlib import Path

from . import scrub

SKIP_DIRS = {".git", "__pycache__", ".hg", ".svn", "node_modules", ".venv", "venv"}


class PackError(ValueError):
    """A pack the tool refuses to emit (bad path, symlink, or secret findings)."""


def _display(path: Path, base: Path) -> str:
    try:
        return path.relative_to(base).as_posix()
    except ValueError:
        return path.as_posix()


def collect(paths: list[str], base: Path | None = None) -> tuple[list[Path], list[str]]:
    """The files to pack (in order, de-duplicated) and the notes on what was skipped."""
    base = base or Path.cwd()
    files: list[Path] = []
    notes: list[str] = []
    seen: set[Path] = set()
    for raw in paths:
        p = Path(raw) if Path(raw).is_absolute() else base / raw
        if p.is_symlink():
            raise PackError(f"{raw}: is a symlink; pack never follows symlinks")
        if not p.exists():
            raise PackError(f"{raw}: no such file or directory")
        if p.is_file():
            candidates = [p]
        else:
            candidates = []
            for dirpath, dirnames, filenames in os.walk(p, followlinks=False):
                d = Path(dirpath)
                kept = []
                for name in sorted(dirnames):
                    sub = d / name
                    if sub.is_symlink():
                        notes.append(f"skipped symlink: {_display(sub, base)}")
                    elif name not in SKIP_DIRS:
                        kept.append(name)
                dirnames[:] = kept
                for name in sorted(filenames):
                    f = d / name
                    if f.is_symlink():
                        notes.append(f"skipped symlink: {_display(f, base)}")
                    else:
                        candidates.append(f)
        for f in candidates:
            key = f.resolve()
            if key not in seen:
                seen.add(key)
                files.append(f)
    return files, notes


def _tree(files: list[Path], base: Path) -> str:
    lines = []
    shown: set[str] = set()
    for f in files:
        parts = _display(f, base).split("/")
        for depth in range(len(parts)):
            key = "/".join(parts[: depth + 1])
            if key in shown:
                continue
            shown.add(key)
            suffix = "" if depth == len(parts) - 1 else "/"
            lines.append("  " * depth + parts[depth] + suffix)
    return "\n".join(lines)


def _fence_for(text: str) -> str:
    longest, run = 0, 0
    for ch in text:
        run = run + 1 if ch == "`" else 0
        longest = max(longest, run)
    return "`" * max(3, longest + 1)


def pack(paths: list[str], max_lines: int | None = None, allow_findings: bool = False,
         base: Path | None = None) -> tuple[str, list[str]]:
    """Return (packed Markdown, notes). Raises PackError when it refuses."""
    base = base or Path.cwd()
    if max_lines is not None and max_lines < 1:
        raise PackError("--max-lines must be 1 or more")
    files, notes = collect(paths, base)

    bodies: list[tuple[str, str]] = []
    findings: list[str] = []
    for f in files:
        rel = _display(f, base)
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            notes.append(f"skipped non-UTF-8 (binary?) file: {rel}")
            continue
        for hit in scrub.scan(text):
            findings.append(f"{rel}:{hit.line}: {hit.rule}")
        bodies.append((rel, text))

    if findings and not allow_findings:
        raise PackError(
            "secret-shaped strings found; nothing emitted (remove them, or rerun with "
            "--allow-findings if they are not secrets):\n  " + "\n  ".join(findings))
    if findings:
        notes += [f"allowed finding: {x}" for x in findings]

    out = ["# Code excerpts", "", "## File tree", "", "```", _tree([base / r for r, _ in bodies], base)
           if bodies else "(no files)", "```", ""]
    for rel, text in bodies:
        lines = text.splitlines()
        shown = lines if max_lines is None else lines[:max_lines]
        width = len(str(len(shown))) if shown else 1
        numbered = "\n".join(f"{i:>{width}} | {l}" for i, l in enumerate(shown, start=1))
        fence = _fence_for(numbered)
        out += [f"<!-- path: {rel} -->", "", fence, numbered, fence]
        if len(shown) < len(lines):
            out.append(f"<!-- truncated: {rel} shows {len(shown)} of {len(lines)} lines (--max-lines {max_lines}) -->")
        out.append("")
    return "\n".join(out).rstrip() + "\n", notes
