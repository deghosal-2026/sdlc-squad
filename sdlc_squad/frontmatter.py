"""Minimal, dependency-free frontmatter reader for the kit's Markdown files.

Supports exactly the shape the kit uses: a leading ``---`` block of ``key: value``
lines, plus one level of nesting for a map such as::

    metadata:
      role: pmt
      output-schema: shared/output-schemas/confluence-prd-or-rfc.md

Values are strings; a value may be YAML-quoted ("…" or '…'), which is how a description
containing ": " stays valid YAML. Anything richer (lists, multi-line scalars) is out of scope on
purpose: the kit's frontmatter stays simple enough to check without a YAML library.
"""

from __future__ import annotations

from pathlib import Path

Frontmatter = dict[str, "str | dict[str, str]"]


def _unquote(value: str) -> str:
    """Strip YAML quoting from a scalar: "…" (with \\" and \\\\ escapes) or '…' ('' = ')."""
    if len(value) >= 2 and value[0] == value[-1] == '"':
        return value[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def parse(text: str) -> Frontmatter | None:
    """Return the frontmatter of ``text``, or ``None`` if there is no closed block."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fields: Frontmatter = {}
    current_map: dict[str, str] | None = None
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indented = line[:1] in (" ", "\t")
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key, value = key.strip(), _unquote(value.strip())
        if indented and current_map is not None:
            current_map[key] = value
            continue
        if value == "":
            current_map = {}
            fields[key] = current_map
        else:
            current_map = None
            fields[key] = value
    return None


def read(path: Path) -> Frontmatter | None:
    return parse(path.read_text(encoding="utf-8"))


def skill_meta(path: Path) -> dict[str, str]:
    """A skill's kit fields (role, status, created, output-schema) from ``metadata:``."""
    fields = read(path) or {}
    meta = fields.get("metadata")
    return dict(meta) if isinstance(meta, dict) else {}
