"""Cross-artifact trace (L3, K9).

Run:  python3 tests/lint/test_trace.py
"""

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


trace = load("trace_tool", "scripts/trace.py")
lint = load("lint", "scripts/lint-artifact.py")

TASKS = """# Design
| ID | Task | Depends on | Serves | Status |
|---|---|---|---|---|
| T-1 | a | T-2 | REQ-9 | |
| T-2 | b | T-1 | US-1 | |
"""
STORIES = """# Epic
- **REQ-1** one
- **REQ-2** two

| ID | Summary | Serves |
|---|---|---|
| US-1 | s | REQ-1 |
"""


def run(files):
    with tempfile.TemporaryDirectory() as d:
        for name, text in files.items():
            (Path(d) / name).write_text(text, encoding="utf-8")
        data = trace.read(Path(d))
        return data, trace.check(data)


class Trace(unittest.TestCase):
    def test_fixture_chain_is_clean(self):
        files = {}
        for sk in ("pmt/draft-prd", "pmt/slice-mvp-and-stories", "tpm/program-roadmap-and-deps",
                   "sde/technical-design-and-breakdown"):
            text = (ROOT / "tests" / sk / "fixture.md").read_text(encoding="utf-8")
            files[sk.split("/")[1] + ".md"] = lint.fixture_artifacts(text)[0][0]
        data, findings = run(files)
        self.assertEqual(findings, [])
        self.assertEqual(trace.ready(data, set()), ["T-1"])

    def test_seeded_breaks(self):
        _, findings = run({"s.md": STORIES, "t.md": TASKS})
        messages = " | ".join(f"{rule} {msg}" for _, rule, msg in findings)
        self.assertIn("T-RESOLVE T-1 serves REQ-9", messages)
        self.assertIn("T-ORPHAN no story serves REQ-2", messages)
        self.assertIn("T-CYCLE", messages)

    def test_field_test_defects_r3_and_r4(self):
        data = trace.read(ROOT / "field-test/01-kubernetes/artifacts")
        findings = trace.check(data)
        clashes = {msg.split()[0] for _, rule, msg in findings if rule == "T-DEP-CLASH"}
        self.assertEqual(clashes, {"DEP-1", "DEP-4"})
        self.assertTrue(any(rule == "T-SERVES" for _, rule, _ in findings))

    def test_ready_uses_only_the_users_done_marks(self):
        data, _ = run({"t.md": "| ID | Task | Depends on | Serves |\n|---|---|---|---|\n"
                               "| T-1 | a | — | x |\n| T-2 | b | T-1 | x |\n"})
        self.assertEqual(trace.ready(data, set()), ["T-1"])
        self.assertEqual(trace.ready(data, {"T-1"}), ["T-2"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
