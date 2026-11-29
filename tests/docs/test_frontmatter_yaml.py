"""Skill frontmatter is valid YAML and the kit's own parser reads it identically (F9).

Agent Skills harnesses parse SKILL.md frontmatter as real YAML, so a description with an
unquoted ": " would break them even though the kit's minimal parser coped. Skipped (not
failed) where PyYAML is not installed; CI installs it.

Run:  python3 tests/docs/test_frontmatter_yaml.py
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from sdlc_squad import frontmatter  # noqa: E402

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None


@unittest.skipIf(yaml is None, "PyYAML not installed")
class FrontmatterYaml(unittest.TestCase):
    def test_every_skill_parses_as_yaml_and_matches(self):
        for path in sorted((ROOT / "skills").glob("*/*/SKILL.md")):
            block = path.read_text(encoding="utf-8").split("---", 2)[1]
            data = yaml.safe_load(block)
            kit = frontmatter.read(path)
            rel = path.relative_to(ROOT)
            self.assertIsInstance(data, dict, f"{rel}: frontmatter is not a YAML map")
            self.assertEqual(data["name"], kit["name"], f"{rel}: name differs")
            self.assertEqual(data["description"], kit["description"], f"{rel}: description differs")
            meta = {k: str(v) for k, v in data["metadata"].items()}
            self.assertEqual(meta, kit["metadata"], f"{rel}: metadata differs")


if __name__ == "__main__":
    unittest.main(verbosity=2)
