"""CLI verbs (U2): `list`, `prompt --org`, `prompt --out`, `init`.

Run:  python3 tests/cli/test_verbs.py
"""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from sdlc_squad import cli, frontmatter  # noqa: E402


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = cli.main(argv)
    return code, out.getvalue(), err.getvalue()


class ListVerb(unittest.TestCase):
    def test_every_skill_on_disk_listed_with_its_frontmatter_status(self):
        rows = [r for r in cli.catalog(ROOT) if r["kind"] == "skill"]
        on_disk = sorted(p.parent.relative_to(ROOT / "skills").as_posix()
                         for p in (ROOT / "skills").glob("*/*/SKILL.md"))
        self.assertEqual(sorted(r["name"] for r in rows), on_disk)
        for r in rows:
            meta = frontmatter.skill_meta(ROOT / "skills" / r["name"] / "SKILL.md")
            self.assertEqual(r["status"], meta["status"], r["name"])

    def test_roles_derived_from_tree_without_template(self):
        roles = [r["name"] for r in cli.catalog(ROOT) if r["kind"] == "role"]
        expected = sorted(p.stem for p in (ROOT / "roles").glob("*.md") if not p.name.startswith("_"))
        self.assertEqual(roles, expected)

    def test_role_filter_and_summary_line(self):
        code, out, _ = run(["list", "--role", "sdm"])
        self.assertEqual(code, 0)
        self.assertIn("sdm/sprint-planning-and-capacity  [built]", out)
        self.assertNotIn("pmt/", out)
        n = len(cli.skills_for("sdm", ROOT))
        self.assertIn(f"1 role(s), {n} skill(s)", out)


class OrgFlag(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.org = Path(self.tmp.name) / "my-org.md"
        self.org.write_text("# My org\n\nSprint length: 2 weeks (ACME-ORG-MARKER)\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_org_replaces_glossary_in_place(self):
        out = cli.assemble("sdm", "sprint-retro", root=ROOT, org=self.org)
        template = (ROOT / "shared/glossary-and-org.md").read_text(encoding="utf-8").rstrip()
        self.assertNotIn(template, out, "the template must not load alongside my-org.md")
        self.assertIn("ACME-ORG-MARKER", out)
        conv = out.index("<!-- shared/system-conventions.md -->")
        org = out.index("<!-- my-org.md (in place of shared/glossary-and-org.md) -->")
        role = out.index("<!-- roles/sdm.md -->")
        self.assertLess(conv, org)
        self.assertLess(org, role)

    def test_example_file_refused(self):
        code, _, err = run(["prompt", "--role", "sdm", "--skill", "sprint-retro",
                            "--org", str(ROOT / "shared/glossary-and-org.EXAMPLE.md")])
        self.assertEqual(code, 2)
        self.assertIn("EXAMPLE", err)

    def test_missing_org_refused(self):
        code, _, err = run(["prompt", "--role", "sdm", "--skill", "sprint-retro",
                            "--org", str(Path(self.tmp.name) / "nope.md")])
        self.assertEqual(code, 2)
        self.assertIn("no such file", err)

    def test_out_writes_file_and_never_overwrites(self):
        target = Path(self.tmp.name) / "load.md"
        code, out, _ = run(["prompt", "--role", "sdm", "--skill", "sprint-retro", "--out", str(target)])
        self.assertEqual((code, out), (0, ""))
        self.assertEqual(target.read_text(encoding="utf-8"), cli.assemble("sdm", "sprint-retro", root=ROOT))
        target.write_text("mine", encoding="utf-8")
        code, _, err = run(["prompt", "--role", "sdm", "--skill", "sprint-retro", "--out", str(target)])
        self.assertEqual(code, 2)
        self.assertEqual(target.read_text(encoding="utf-8"), "mine")


class InitVerb(unittest.TestCase):
    def test_scaffold_then_never_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "team"
            code, out, _ = run(["init", str(target)])
            self.assertEqual(code, 0)
            org = target / "my-org.md"
            self.assertEqual(org.read_text(encoding="utf-8"),
                             (ROOT / "shared/glossary-and-org.md").read_text(encoding="utf-8"))
            self.assertTrue((target / "output").is_dir())
            org.write_text("filled by the user", encoding="utf-8")
            code, out, _ = run(["init", str(target)])
            self.assertEqual(code, 0)
            self.assertIn("not overwritten", out)
            self.assertEqual(org.read_text(encoding="utf-8"), "filled by the user")

    def test_never_copies_the_example(self):
        with tempfile.TemporaryDirectory() as tmp:
            cli.init(Path(tmp))
            example = (ROOT / "shared/glossary-and-org.EXAMPLE.md").read_text(encoding="utf-8")
            self.assertNotEqual((Path(tmp) / "my-org.md").read_text(encoding="utf-8"), example)

    def test_refuses_inside_the_kit(self):
        code, _, err = run(["init", str(ROOT / "output")])
        self.assertEqual(code, 2)
        self.assertIn("inside the kit", err)


if __name__ == "__main__":
    unittest.main(verbosity=2)
