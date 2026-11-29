"""Read the first Markdown table of a file, for the calculators."""

import re
from pathlib import Path


def first_table(path: Path):
    """(header cells, [row cells]) of the first table, or a refusal."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    split = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
    for i in range(len(lines) - 1):
        if lines[i].startswith("|") and re.match(r"\|?[\s:|-]+$", lines[i + 1]):
            header, rows = split(lines[i]), []
            for line in lines[i + 2:]:
                if not line.startswith("|"):
                    break
                row = split(line)
                if len(row) != len(header):
                    raise SystemExit(f"{path}: a row has {len(row)} cells, the header {len(header)}")
                rows.append(row)
            if rows:
                return header, rows
    raise SystemExit(f"{path}: no Markdown table with rows")
