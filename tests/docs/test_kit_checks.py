"""Whole-kit gate checks (L5): the tree passes, and each check fails on a seeded break.

Run:  python3 tests/docs/test_kit_checks.py
"""

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("check_kit", ROOT / "scripts/check-kit.py")
kit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kit)


def tree(tmp: Path, fixture=True, run="sde/x", schema_bound=True, version=True) -> Path:
    def write(rel, text):
        p = tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    binding = "shared/output-schemas/s.md" if schema_bound else "none"
    write("skills/sde/x/SKILL.md",
          f"---\nname: x\ndescription: x. Use when x.\nmetadata:\n  role: sde\n  status: built\n"
          f"  created: 2026-01-01\n  output-schema: {binding}\n---\n")
    write("shared/output-schemas/s.md", "# s\nVersion: 0.1.3\n" if version else "# s\n")
    write("tests/results/run.md", f"ran {run}\n")
    if fixture:
        write("tests/sde/x/fixture.md", "# f\n")
    return tmp


class KitChecks(unittest.TestCase):
    def run_on(self, **kw):
        with tempfile.TemporaryDirectory() as d:
            return kit.check(tree(Path(d), **kw))

    def test_real_repo_passes(self):
        self.assertEqual(kit.check(ROOT), [])

    def test_good_tree_passes(self):
        self.assertEqual(self.run_on(), [])

    def test_built_without_fixture(self):
        self.assertIn("no fixture", " ".join(self.run_on(fixture=False)))

    def test_built_without_run(self):
        self.assertIn("no run record", " ".join(self.run_on(run="sde/x-longer-name")))

    def test_schema_without_version(self):
        self.assertIn("version", " ".join(self.run_on(version=False)))

    def test_unbound_schema(self):
        self.assertIn("binding", " ".join(self.run_on(schema_bound=False)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
