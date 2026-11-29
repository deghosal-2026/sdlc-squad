"""CLI test: `sdlc-squad prompt` output == the canonical files, in load order, including
the skill's bound output schema (docs/0.1.3-plans F1).

Run:  python3 tests/cli/test_prompt.py
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from sdlc_squad import cli, frontmatter  # noqa: E402

ORDER = (
    "shared/system-conventions.md",
    "shared/glossary-and-org.md",
    "roles/sdm.md",
    "skills/sdm/sprint-planning-and-capacity/SKILL.md",
    "shared/output-schemas/sprint-plan-and-capacity.md",
)


def all_skills():
    for role in cli.ROLES:
        for skill_dir in sorted((ROOT / "skills" / role).iterdir()):
            if skill_dir.is_dir():
                yield role, skill_dir.name


class PromptAssembly(unittest.TestCase):
    def test_contains_canonical_files_in_order(self):
        out = cli.assemble("sdm", "sprint-planning-and-capacity", root=ROOT)
        positions = []
        for rel in ORDER:
            body = (ROOT / rel).read_text(encoding="utf-8").rstrip()
            self.assertIn(body, out, f"{rel} not found verbatim in the assembled load")
            positions.append(out.index(body))
        self.assertEqual(positions, sorted(positions), "files are out of load order")

    def test_all_20_skills_assemble(self):
        count = 0
        for role, skill in all_skills():
            cli.assemble(role, skill, root=ROOT)
            count += 1
        self.assertEqual(count, 20, "expected 20 skills to assemble")

    def test_declared_schema_is_in_every_load(self):
        """F1: a skill that declares metadata.output-schema ships it in its load."""
        for role, skill in all_skills():
            schema = frontmatter.skill_meta(ROOT / f"skills/{role}/{skill}/SKILL.md")["output-schema"]
            out = cli.assemble(role, skill, root=ROOT)
            if schema == "none":
                self.assertNotIn("<!-- shared/output-schemas/", out, f"{role}/{skill} declares none")
            else:
                body = (ROOT / schema).read_text(encoding="utf-8").rstrip()
                self.assertIn(body, out, f"{role}/{skill}: bound schema {schema} missing from load")

    def test_missing_skill_raises(self):
        with self.assertRaises(FileNotFoundError):
            cli.assemble("sdm", "no-such-skill", root=ROOT)

    def test_source_checkout_wins_over_build_copy(self):
        """A stale `make sync` copy must never shadow the live kit in a checkout."""
        self.assertEqual(cli.kit_root().resolve(), ROOT.resolve())


if __name__ == "__main__":
    unittest.main(verbosity=2)
