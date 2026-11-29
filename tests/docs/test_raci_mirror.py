"""RACI mirror (F12): shared/raci.md is the one matrix; every copy of it must agree.

- each role file's `## Decision rights (RACI)` column equals its column in the matrix;
- each role's "Reviews in others' artifacts" table has one row per cell where the role is C;
- each SKILL.md `## RACI row` line names a real row, and every role cell it lists matches.

Run:  python3 tests/docs/test_raci_mirror.py
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ("pmt", "tpm", "sdm", "sde", "uxd", "sre", "sec", "dat")


def _cells(line: str) -> list[str]:
    return [c.strip().strip("*") for c in line.strip().strip("|").split("|")]


def matrix() -> dict[str, dict[str, str]]:
    text = (ROOT / "shared/raci.md").read_text(encoding="utf-8")
    block = text.split("## Matrix", 1)[1].split("\n## ", 1)[0]
    rows = [l for l in block.splitlines() if l.startswith("|")][2:]
    out = {}
    for line in rows:
        cells = _cells(line)
        out[cells[0]] = dict(zip(ROLES, cells[1:1 + len(ROLES)]))
    return out


class RaciMirror(unittest.TestCase):
    def setUp(self):
        self.m = matrix()
        self.assertTrue(self.m, "no decision rows parsed")
        for row, cols in self.m.items():
            self.assertEqual(list(cols.values()).count("A/R"), 1, f"row '{row}' needs exactly one A")

    def test_role_columns_match(self):
        for role in ROLES:
            text = (ROOT / f"roles/{role}.md").read_text(encoding="utf-8")
            block = text.split("## Decision rights (RACI)", 1)[1].split("\n## ", 1)[0]
            rows = [l for l in block.splitlines() if l.startswith("|")][2:]
            mirror = {_cells(l)[0]: _cells(l)[1] for l in rows}
            expected = {row: cols[role] for row, cols in self.m.items()}
            self.assertEqual(mirror, expected, f"roles/{role}.md RACI column drifts from shared/raci.md")

    def test_review_rows_cover_exactly_the_c_cells(self):
        for role in ROLES:
            text = (ROOT / f"roles/{role}.md").read_text(encoding="utf-8")
            block = text.split("## Reviews in others' artifacts", 1)[1].split("\n## ", 1)[0]
            rows = [l for l in block.splitlines() if l.startswith("|")][2:]
            c_cells = sum(1 for cols in self.m.values() if cols[role] == "C")
            self.assertEqual(len(rows), c_cells,
                             f"roles/{role}.md has {len(rows)} review rows; {role.upper()} is C on {c_cells}")

    def test_skill_raci_rows_match(self):
        for path in sorted(ROOT.glob("skills/*/*/SKILL.md")):
            text = path.read_text(encoding="utf-8")
            section = text.split("## RACI row", 1)[1].split("\n## ", 1)[0]
            rel = path.relative_to(ROOT)
            # Split at each backticked row name so a two-row skill is checked row by row.
            parts = re.split(r"`([^`]+)`", section)
            named = [(parts[i], parts[i + 1]) for i in range(1, len(parts) - 1, 2) if parts[i] in self.m]
            self.assertTrue(named, f"{rel}: RACI row names no row of shared/raci.md")
            for row, cells in named:
                for match in re.finditer(r"\b(PMT|TPM|SDM|SDE|UXD|SRE|SEC|DAT)\s+\**(A/R|C|I|—)\**", cells):
                    role, cell = match.group(1).lower(), match.group(2)
                    self.assertEqual(cell, self.m[row][role],
                                     f"{rel}: row '{row}' says {role.upper()} {cell}, "
                                     f"shared/raci.md says {self.m[row][role]}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
