"""Offline tools: calc-capacity (L9), stories-to-csv (U4), roadmap-to-ics (U12).

Acceptance data comes from the fixtures: the Sprint 14 capacity rows (net 7.5/7.5/8.0/6.0/
8.0/8.0 = 45.0), the slice-mvp-and-stories Stories table, the program roadmap's MS rows.

Run:  python3 tests/cli/test_tools.py
"""

import csv
import importlib.util
import io
import re
import sys
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).resolve().parent / "data"


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cap, csvx, ics = load("calc-capacity"), load("stories-to-csv"), load("roadmap-to-ics")


def fixture_section(rel):
    text = (ROOT / rel).read_text(encoding="utf-8")
    return text.split("## Expected artifact", 1)[1].split("\n## Checks", 1)[0]


class CalcCapacity(unittest.TestCase):
    def setUp(self):
        self.roster = (DATA / "sprint-14-roster.md").read_text(encoding="utf-8")
        self.out = cap.render(cap.compute(self.roster, Decimal(8)))

    def test_reproduces_fixture_net_column_and_total(self):
        fx = fixture_section("tests/sdm/sprint-planning-and-capacity/fixture.md")
        want = re.findall(r"^\| ([A-F]) \|.*\| ([\d.]+) \|$", fx, re.M)
        got = re.findall(r"^\| ([A-F]) \|.*\| ([\d.]+) \|$", self.out, re.M)
        self.assertEqual(got, want)
        self.assertEqual([n for _, n in got], ["7.5", "7.5", "8.0", "6.0", "8.0", "8.0"])
        total = re.search(r"^Team net focus: .*$", fx, re.M).group(0)
        self.assertIn(total, self.out)

    def test_shows_the_arithmetic(self):
        self.assertIn("1.5 (12 h ÷ 8 h)", self.out)
        self.assertIn("- D: 10 − 2 − 1.5 − 0 − 0.5 = 6.0", self.out)

    def test_confirm_input_never_yields_a_number(self):
        seeded = self.roster.replace("| D | 10 | 2 |", "| D | 10 | [CONFIRM: PTO] |")
        out = cap.render(cap.compute(seeded, Decimal(8)))
        self.assertRegex(out, r"\| D \|.*\| \[CONFIRM: PTO days for D\] \|")
        self.assertIn("Team net focus: [CONFIRM:", out)
        self.assertNotIn("45.0", out)
        self.assertNotIn("39.0", out)

    def test_hours_without_hours_per_day_refused(self):
        with self.assertRaises(cap.Refused):
            cap.compute(self.roster, None)

    def test_bad_cells_refused(self):
        for bad in ("| A | 10 | x |", "| A | 10 | -1 |"):
            with self.assertRaises(cap.Refused):
                cap.compute(self.roster.replace("| A | 10 | 0 |", bad), Decimal(8))
        with self.assertRaises(cap.Refused):
            cap.compute(self.roster.replace("| A | 10 | 0 |", "| A | 1 | 0 |"), Decimal(8))


class StoriesToCsv(unittest.TestCase):
    def setUp(self):
        self.text = fixture_section("tests/pmt/slice-mvp-and-stories/fixture.md")

    def test_fixture_exports_one_row_per_story(self):
        out, confirms = csvx.export(self.text)
        rows = list(csv.DictReader(io.StringIO(out)))
        self.assertEqual(list(rows[0].keys()), csvx.CSV_COLUMNS)
        self.assertEqual([r["Story ID"] for r in rows], ["US-1", "US-2", "US-3"])
        self.assertEqual(rows[0]["Summary"], "Guest views order status via a link")
        self.assertEqual({r["Issue Type"] for r in rows}, {"Story"})
        self.assertEqual(rows[0]["Dependencies"], "DEP-1, DEP-2")
        self.assertEqual(rows[0]["Priority"], "[CONFIRM: priority]", "values are copied, never mapped")
        self.assertIn("AC-2 Given the flag", rows[0]["Description"])
        self.assertGreater(confirms, 0)

    def test_epic_row_refused(self):
        bad = self.text.replace("| US-3 | An archived order shows the archived message | Story |",
                                "| US-3 | An archived order shows the archived message | Epic |")
        with self.assertRaises(csvx.Refused):
            csvx.export(bad)

    def test_malformed_table_refused_by_l1(self):
        bad = self.text.replace("| US-2 | The status page shows no personal data | Story | [CONFIRM: priority] | S | — | REQ-2 |",
                                "| US-2 | The status page shows no personal data | Story | S | — | REQ-2 |")
        self.assertNotEqual(bad, self.text)
        with self.assertRaises(csvx.Refused) as ctx:
            csvx.export(bad)
        self.assertIn("U-TABLE", str(ctx.exception))


class RoadmapToIcs(unittest.TestCase):
    def setUp(self):
        self.text = fixture_section("tests/tpm/program-roadmap-and-deps/fixture.md")
        self.out, self.skipped = ics.to_ics(self.text)

    def test_dated_milestones_become_all_day_events(self):
        self.assertEqual(self.out.count("BEGIN:VEVENT"), 2)
        self.assertIn("DTSTART;VALUE=DATE:20261204\r\nDTEND;VALUE=DATE:20261205", self.out)
        self.assertIn("DTSTART;VALUE=DATE:20261218\r\nDTEND;VALUE=DATE:20261219", self.out)
        self.assertIn("SUMMARY:MS-1 Checkout emits order-status events", self.out)
        self.assertTrue(all(len(l.encode()) <= 75 for l in self.out.split("\r\n")))

    def test_confirm_rows_absent_and_reported(self):
        self.assertNotIn("MS-2", self.out)
        self.assertEqual(len(self.skipped), 1)
        self.assertTrue(self.skipped[0].startswith("MS-2 "))

    def test_invalid_date_skipped(self):
        out, skipped = ics.to_ics(self.text.replace("| 2026-12-04 |", "| 2026-02-30 |"))
        self.assertNotIn("MS-1", out)
        self.assertEqual(len(skipped), 2)

    def test_deterministic(self):
        self.assertEqual(ics.to_ics(self.text)[0], self.out)
        self.assertIn("DTSTAMP:20261201T000000Z", self.out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
