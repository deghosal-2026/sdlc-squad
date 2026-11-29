"""Artifact linter (L1, L2, L5 fixture-schema, L6).

- every fixture's expected artifact lints clean against its own skill (L6 dogfood);
- each universal rule fails on a seeded break;
- the stored 2026-11-28 run replies, all of which open with chat text, fail U-START (L6 corpus).

Run:  python3 tests/lint/test_lint.py
"""

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("lint", ROOT / "scripts/lint-artifact.py")
lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lint)

SKILL = "sdm/standup-execution"
GOOD = """# Standup — Order-Status squad, 2026-12-14

Kit 0.1.3 · Skill sdm/standup-execution · Schema none

## Round

| Item | Assignee | Today | Blocker | Carry-risk |
|---|---|---|---|---|
| ORD-110 | A | continue | DEP-2 | [CONFIRM: risk] |

## Import target

Confluence — the sprint's standup notes page.
"""


def rules(text, skill=SKILL):
    return {r for _, r, _ in lint.lint(text, skill)[0]}


class Lint(unittest.TestCase):
    def test_every_fixture_expected_artifact_is_clean(self):
        for fx in sorted(ROOT.glob("tests/*/*/fixture.md")):
            role, skill = fx.parts[-3], fx.parts[-2]
            for part, offset in lint.fixture_artifacts(fx.read_text(encoding="utf-8")):
                found = lint.lint(part, f"{role}/{skill}", offset)[0]
                self.assertEqual(found, [], f"{fx.relative_to(ROOT)}: {found[:3]}")

    def test_good_artifact_is_clean(self):
        self.assertEqual(rules(GOOD), set())

    def test_seeded_breaks(self):
        cases = {
            "U-START": "Here is your standup.\n\n" + GOOD,
            "U-IMPORT": GOOD + "\n## Next steps\n\nAsk me anything.\n",
            "U-STAMP": GOOD.replace("Kit 0.1.3 · Skill sdm/standup-execution · Schema none\n", ""),
            "U-HTML": GOOD.replace("| A | continue", "| A<br>B | continue"),
            "U-EMOJI": GOOD.replace("DEP-2 |", "DEP-2 \U0001F6A8 |"),
            "U-DATE": GOOD.replace("2026-12-14", "12/14/2026"),
            "U-ID": GOOD.replace("DEP-2 |", "R2 |"),
            "U-CONFIRM": GOOD.replace("[CONFIRM: risk]", "[risk: CONFIRM]"),
            "U-TABLE": GOOD.replace("| ORD-110 | A |", "| ORD-110 | A | extra |"),
            "U-HEADER": GOOD.replace("| Item | Assignee |", "| Ticket | Assignee |"),
        }
        for rule, text in cases.items():
            self.assertIn(rule, rules(text), f"{rule} not raised on its seeded break")

    def test_older_schema_stamp_is_a_note_not_a_finding(self):
        skill = "pmt/draft-prd"
        lines = ["# PRD", "", "Kit 0.1.2 · Skill pmt/draft-prd · Schema confluence-prd-or-rfc@0.1.2"]
        _, message, note = lint.stamp_check(lines, skill)
        self.assertTrue(note and "older schema" in message, message)
        lines[2] = lines[2].replace("@0.1.2", "@9.0.0")
        self.assertFalse(lint.stamp_check(lines, skill)[2])

    def test_owner_role_title(self):
        text = GOOD.replace("## Round", "## Blocker log\n\n| Blocker | Item | Owner | Since | Age (working days) | Next step | By | Escalate to | Status (open / closed / carried) |\n|---|---|---|---|---|---|---|---|---|\n| DEP-2 | ORD-110 | TPM | 2026-12-09 | 3 | escalate | 2026-12-14 | Sam Ortiz | open |\n\n## Round")
        self.assertIn("U-OWNER", rules(text))

    def test_stored_run_replies_fail_reply_shape(self):
        run = ROOT / "tests/results/run-2026-11-28-v0.1.3/artifacts"
        for f in sorted(run.glob("*.md")):
            role, skill = f.stem.split("-", 1)
            self.assertIn("U-START", rules(f.read_text(encoding="utf-8"), f"{role}/{skill}"), f.name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
