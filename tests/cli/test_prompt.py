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
    def test_every_skill_has_a_sample(self):
        for role, skill in all_skills():
            sample = cli.example(role, skill)
            self.assertGreater(len(sample.splitlines()), 1, f"{role}/{skill}")

    def test_prompt_example_appends_sample_without_paste_line(self):
        import io, contextlib
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = cli.main(["prompt", "--role", "sdm", "--skill", "sprint-planning-and-capacity", "--example"])
        self.assertEqual(rc, 0)
        self.assertIn("Plan Sprint 14", out.getvalue())
        self.assertNotIn("[PASTE", out.getvalue().split("---")[-1])
        self.assertIn("load ready", err.getvalue())

    def test_contains_canonical_files_in_order(self):
        out = cli.assemble("sdm", "sprint-planning-and-capacity", root=ROOT)
        positions = []
        for rel in ORDER:
            body = (ROOT / rel).read_text(encoding="utf-8").rstrip()
            self.assertIn(body, out, f"{rel} not found verbatim in the assembled load")
            positions.append(out.index(body))
        self.assertEqual(positions, sorted(positions), "files are out of load order")

    def test_every_skill_assembles(self):
        on_disk = sorted(p.parent.relative_to(ROOT / "skills").as_posix()
                         for p in (ROOT / "skills").glob("*/*/SKILL.md"))
        assembled = []
        for role, skill in all_skills():
            cli.assemble(role, skill, root=ROOT)
            assembled.append(f"{role}/{skill}")
        self.assertEqual(sorted(assembled), on_disk, "every skill folder on disk assembles; count derived")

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

    def test_path_like_skill_rejected(self):
        """E10: --skill accepts folder names only, never paths."""
        for bad in ("../../WHAT-THIS-IS", "sprint-retro/../x", "a/b", ".hidden", "no-such-skill"):
            with self.assertRaises(cli.UnknownSkill, msg=bad):
                cli.validate_skill("sdm", bad, root=ROOT)
        cli.validate_skill("sdm", "sprint-retro", root=ROOT)  # a real name passes

    def test_prompt_exit_code_and_hint(self):
        import contextlib, io
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            code = cli.main(["prompt", "--role", "sdm", "--skill", "../../x"])
        self.assertEqual(code, 2)
        self.assertIn("no paths", err.getvalue())
        self.assertIn("sprint-planning-and-capacity", err.getvalue())

    def test_source_checkout_wins_over_build_copy(self):
        """A stale `make sync` copy must never shadow the live kit in a checkout."""
        self.assertEqual(cli.kit_root().resolve(), ROOT.resolve())


if __name__ == "__main__":
    unittest.main(verbosity=2)
