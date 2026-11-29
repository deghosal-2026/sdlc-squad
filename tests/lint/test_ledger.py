"""[CONFIRM] ledger (L4).

Run:  python3 tests/lint/test_ledger.py
"""

import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("ledger", ROOT / "scripts/confirm-ledger.py")
ledger = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ledger)

SAMPLE = """# T

Cadence [CONFIRM: cadence]

| Item | Owner | Note |
|---|---|---|
| a | [CONFIRM: owner] | [CONFIRM] |

## Handoff
Open: [CONFIRM: owner]
"""


class Ledger(unittest.TestCase):
    def test_lines_sections_and_blocking(self):
        self.assertEqual(ledger.ledger(SAMPLE), [
            (3, "[CONFIRM: cadence]", "T", False),
            (7, "[CONFIRM: owner]", "T", True),
            (7, "[CONFIRM]", "T", False),
        ])

    def test_handoff_repeats_only_on_request(self):
        self.assertEqual(len(ledger.ledger(SAMPLE, include_handoff=True)), 4)

    def test_reproduces_every_marker_on_the_field_test_artifacts(self):
        found = sorted((ROOT / "field-test/01-kubernetes").rglob("*.md"))
        self.assertTrue(found)
        for f in found:
            text = f.read_text(encoding="utf-8")
            self.assertEqual(len(ledger.ledger(text, include_handoff=True)),
                             len(re.findall(r"\[CONFIRM(?::[^\]]*)?\]", text)), f.name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
