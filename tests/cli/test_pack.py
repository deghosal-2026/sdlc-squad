"""`sdlc-squad pack` (U11): path markers, line numbers, secret-scan gate, symlink refusal,
--max-lines truncation note.

Seeded secrets are assembled at run time so the repo itself holds no secret-shaped string.

Run:  python3 tests/cli/test_pack.py
"""

import contextlib
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from sdlc_squad import cli, scrub  # noqa: E402
from sdlc_squad.pack import PackError, pack  # noqa: E402

FAKE_AWS = "AKIA" + "Q" * 16
FAKE_GH = "ghp" + "_" + "a1" * 18
FAKE_PEM = "-----BEGIN " + "RSA PRIVATE KEY-----"


class Pack(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        src = self.base / "services" / "status"
        src.mkdir(parents=True)
        (src / "router.py").write_text("def get_status(order_id):\n    return lookup(order_id)\n", encoding="utf-8")
        (src / "models.py").write_text("\n".join(f"line {i}" for i in range(1, 11)) + "\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_tree_markers_and_line_numbers(self):
        text, notes = pack(["services"], base=self.base)
        self.assertIn("## File tree", text)
        self.assertIn("services/\n  status/\n    models.py\n    router.py", text)
        self.assertIn("<!-- path: services/status/router.py -->", text)
        self.assertIn("1 | def get_status(order_id):", text)
        self.assertIn("2 |     return lookup(order_id)", text)
        self.assertEqual(notes, [])

    def test_max_lines_truncation_note(self):
        text, _ = pack(["services/status/models.py"], max_lines=3, base=self.base)
        self.assertIn("3 | line 3", text)
        self.assertNotIn("line 4", text)
        self.assertIn("<!-- truncated: services/status/models.py shows 3 of 10 lines (--max-lines 3) -->", text)

    def test_secret_gate_refuses_then_allows(self):
        for seeded in (f"KEY = '{FAKE_AWS}'", f"t = {FAKE_GH}", FAKE_PEM, "api_key = 'abcdef0123456789'"):
            with self.subTest(seeded=seeded[:12]):
                f = self.base / "services" / "status" / "config.py"
                f.write_text(f"# config\n{seeded}\n", encoding="utf-8")
                with self.assertRaises(PackError) as ctx:
                    pack(["services"], base=self.base)
                self.assertIn("services/status/config.py:2", str(ctx.exception))
                text, notes = pack(["services"], allow_findings=True, base=self.base)
                self.assertIn("<!-- path: services/status/config.py -->", text)
                self.assertTrue(any(n.startswith("allowed finding") for n in notes))

    def test_named_symlink_refused_and_walked_symlink_skipped(self):
        outside = self.base / "outside.txt"
        outside.write_text("SECRET-OUTSIDE\n", encoding="utf-8")
        link = self.base / "services" / "status" / "leak.txt"
        try:
            os.symlink(outside, link)
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unavailable")
        with self.assertRaises(PackError):
            pack(["services/status/leak.txt"], base=self.base)
        text, notes = pack(["services"], base=self.base)
        self.assertNotIn("SECRET-OUTSIDE", text)
        self.assertIn("skipped symlink: services/status/leak.txt", notes)

    def test_missing_path_refused(self):
        with self.assertRaises(PackError):
            pack(["no/such/path"], base=self.base)

    def test_cli_exit_codes(self):
        cwd = os.getcwd()
        os.chdir(self.base)
        try:
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                self.assertEqual(cli.main(["pack", "services"]), 0)
            self.assertIn("<!-- path: services/status/router.py -->", out.getvalue())
            (self.base / "services" / "s.py").write_text(FAKE_PEM + "\n", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()) as o, contextlib.redirect_stderr(io.StringIO()) as e:
                self.assertEqual(cli.main(["pack", "services"]), 2)
            self.assertEqual(o.getvalue(), "", "nothing is emitted when the gate refuses")
            self.assertIn("private-key", e.getvalue())
        finally:
            os.chdir(cwd)

    def test_scrub_is_clean_on_the_kit_fixtures(self):
        """The fixtures are synthetic by rule; the gate must not fire on them."""
        hits = []
        for f in sorted((ROOT / "tests").glob("*/*/fixture.md")):
            hits += [f"{f.relative_to(ROOT)}:{h.line} {h.rule}" for h in scrub.scan(f.read_text(encoding="utf-8"))]
        self.assertEqual(hits, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
