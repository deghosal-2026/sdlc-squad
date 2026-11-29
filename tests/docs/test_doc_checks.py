"""Doc-check tests: the tooling behind `make check-links` / `make check-frontmatter`.

Each script must pass on the real repo and fail on a seeded break (I7's acceptance).

Run:  python3 tests/docs/test_doc_checks.py
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LINK_SCRIPT = ROOT / "scripts" / "check-links.py"
FM_SCRIPT = ROOT / "scripts" / "check-frontmatter.py"


def run(script: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True,
        text=True,
    )


class CheckLinks(unittest.TestCase):
    def test_real_repo_passes(self):
        result = run(LINK_SCRIPT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_seeded_broken_link_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.md").write_text("see [missing](missing.md)\n", encoding="utf-8")
            result = run(LINK_SCRIPT, str(root))
            self.assertEqual(result.returncode, 1)
            self.assertIn("missing.md", result.stdout)

    def test_external_and_anchor_links_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.md").write_text(
                "[web](https://example.com) [top](#here) [mail](mailto:x@y.z)\n",
                encoding="utf-8",
            )
            self.assertEqual(run(LINK_SCRIPT, str(root)).returncode, 0)


def _skill(root: Path, role: str, name: str, body: str) -> None:
    folder = root / "skills" / role / name
    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text(body, encoding="utf-8")


def _good(name: str = "draft-prd", role: str = "pmt", **meta: str) -> str:
    fields = {"role": role, "status": "built", "created": "2026-01-01", "output-schema": "none"}
    fields.update(meta)
    lines = "".join(f"  {k}: {v}\n" for k, v in fields.items())
    return f"---\nname: {name}\ndescription: Produces x. Use when y.\nmetadata:\n{lines}---\n"


class CheckFrontmatter(unittest.TestCase):
    def test_real_repo_passes(self):
        result = run(FM_SCRIPT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_valid_skill_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _skill(root, "pmt", "draft-prd", _good())
            result = run(FM_SCRIPT, str(root))
            self.assertEqual(result.returncode, 0, result.stdout)

    def test_bad_status_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _skill(root, "pmt", "draft-prd", _good(status="bogus"))
            result = run(FM_SCRIPT, str(root))
            self.assertEqual(result.returncode, 1)
            self.assertIn("bogus", result.stdout)

    def test_name_folder_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _skill(root, "sdm", "sprint-retro", _good(name="wrong-name", role="sdm"))
            self.assertEqual(run(FM_SCRIPT, str(root)).returncode, 1)

    def test_kit_key_at_top_level_fails(self):
        """D21: role/status/created belong under metadata:, not top level."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _skill(root, "pmt", "draft-prd",
                   "---\nname: draft-prd\ndescription: x\nrole: pmt\nstatus: built\n"
                   "created: 2026-01-01\n---\n")
            result = run(FM_SCRIPT, str(root))
            self.assertEqual(result.returncode, 1)
            self.assertIn("not an Agent Skills field", result.stdout)

    def test_missing_schema_file_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _skill(root, "pmt", "draft-prd",
                   _good(**{"output-schema": "shared/output-schemas/nope.md"}))
            result = run(FM_SCRIPT, str(root))
            self.assertEqual(result.returncode, 1)
            self.assertIn("does not exist", result.stdout)

    def test_description_without_when_fails(self):
        """F9: a description must say when to use the skill."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _skill(root, "pmt", "draft-prd",
                   _good().replace("Produces x. Use when y.", "Produces x."))
            result = run(FM_SCRIPT, str(root))
            self.assertEqual(result.returncode, 1)
            self.assertIn("when to use", result.stdout)

    def test_leading_comment_fails(self):
        """Frontmatter must start on line 1 (the old _TEMPLATE.md copy trap)."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _skill(root, "pmt", "draft-prd", "<!-- note -->\n" + _good())
            result = run(FM_SCRIPT, str(root))
            self.assertEqual(result.returncode, 1)
            self.assertIn("line 1", result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
