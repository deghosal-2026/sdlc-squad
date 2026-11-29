"""E7: one source for the session load order.

`sdlc_squad.LOAD_ORDER` is the definition. The bundles, the CLI, and AGENTS.md must
agree with it; this test fails if any of them drifts.

Run:  python3 tests/cli/test_load_order.py
"""

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from sdlc_squad import LOAD_ORDER, cli  # noqa: E402


class LoadOrder(unittest.TestCase):
    def test_agents_md_names_the_load_order(self):
        text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        step = re.search(r"^3\. Load, in order:(.*?)(?=^\d\. )", text, re.S | re.M)
        self.assertIsNotNone(step, "AGENTS.md step 3 ('Load, in order:') not found")
        positions = []
        for entry in LOAD_ORDER:
            self.assertIn(entry, step.group(1), f"AGENTS.md step 3 does not name {entry}")
            positions.append(step.group(1).index(entry))
        self.assertEqual(positions, sorted(positions), "AGENTS.md lists the load out of order")

    def test_bundles_follow_the_cli_load(self):
        """Every bundle carries the same files, in the same order, as `prompt`."""
        for bundle in sorted((ROOT / "usage" / "bundles").glob("*.md")):
            role, skill = bundle.stem.split("-", 1)
            text = bundle.read_text(encoding="utf-8")
            expected = [rel for rel, _ in cli.session_parts(role, skill, ROOT)]
            found = re.findall(r"^<!-- ((?:shared|roles|skills)/\S+\.md)", text, re.M)
            self.assertEqual(found, expected, f"{bundle.name} load differs from the CLI's")

    def test_cli_uses_load_order_constant(self):
        paths = cli.load_order_paths("pmt", "draft-prd", ROOT)
        rels = [str(p.relative_to(ROOT)) for p in paths]
        self.assertEqual(rels[:4], [
            "shared/system-conventions.md",
            "shared/glossary-and-org.md",
            "roles/pmt.md",
            "skills/pmt/draft-prd/SKILL.md",
        ])
        self.assertTrue(rels[4].startswith("shared/output-schemas/"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
