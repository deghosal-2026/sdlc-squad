"""RICE, date and throughput calculators (L9, L14).

Run:  python3 tests/calc/test_calc.py
"""

import datetime as dt
import importlib.util
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / f"scripts/{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rice, dates, throughput = load("calc-rice"), load("calc-dates"), load("calc-throughput")
HEAD = ["Ask", "Reach", "Impact", "Confidence", "Effort"]


class Calc(unittest.TestCase):
    def test_rice_ranks_and_never_scores_a_confirm(self):
        out = rice.scores(HEAD, [["a", "100", "1", "80%", "2"], ["b", "300", "2", "0.5", "1"],
                                 ["c", "[CONFIRM: reach]", "1", "1", "1"], ["d", "10", "1", "1", "[CONFIRM]"]])
        self.assertEqual([x[0] for x in out], ["b", "a", "c", "d"])
        self.assertEqual((out[0][1], out[1][1]), (Decimal("300"), Decimal("40")))
        self.assertEqual((out[2][1], out[3][1]), (None, None))
        self.assertIn("pre-score 10.00", out[3][2])

    def test_rice_refuses_zero_effort(self):
        with self.assertRaises(SystemExit):
            rice.scores(HEAD, [["a", "1", "1", "1", "0"]])

    def test_sprint_dates(self):
        first, last, business = dates.sprints(dt.date(2026, 12, 7), 14, 1, {dt.date(2026, 12, 11)})[0]
        self.assertEqual((first, last, business), (dt.date(2026, 12, 7), dt.date(2026, 12, 20), 9))
        self.assertEqual([x[1] for x in dates.outside("due 2026-12-08 and 2027-01-04", first, last)], ["2027-01-04"])

    def test_throughput_median_matches_hand_work(self):
        head = ["Sprint", "Committed (days)", "Done (days)"]
        history, unit = throughput.read(head, [["11", "20", "12"], ["12", "15", "7"], ["13", "12", "10"]])
        text = "\n".join(throughput.summary(history, unit))
        self.assertIn("median 10 days, range 7 to 12", text)
        self.assertIn("(47 - 29) / 47 = 38.3%", text)
        self.assertIn("Too little history", throughput.summary(history[:2], unit)[-1])

    def test_throughput_refuses_mixed_scales(self):
        with self.assertRaises(SystemExit):
            throughput.read(["Sprint", "Committed (points)", "Done (days)"], [["1", "2", "3"]])


if __name__ == "__main__":
    unittest.main(verbosity=2)
