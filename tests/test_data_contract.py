"""Contract checks for the demo dataset.

The dashboard reads two global objects and indexes into them by hand, so a
missing key is a blank panel at runtime, not an exception. These tests pin the
shape the page actually depends on, plus the arithmetic the board claims to do.

Run from the repo root:

    python -m unittest discover -s tests
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name: str, variable: str) -> dict:
    text = (ROOT / "data" / name).read_text(encoding="utf-8")
    match = re.search(variable + r"\s*=\s*(\{.*\});?\s*$", text, re.S)
    if not match:
        raise AssertionError(f"{name} does not assign {variable}")
    return json.loads(match.group(1))


PERSONNEL = load("personnel_data.js", "window.PERSONNEL_DATA")
JOBS = load("jobs_data.js", "window.JOBS_DATA")


class PersonnelContract(unittest.TestCase):
    def test_top_level_keys_used_by_page(self):
        for key in ("meta", "snapshot", "headcount_trend", "rd", "efficiency", "events"):
            self.assertIn(key, PERSONNEL)

    def test_department_counts_sum_to_total(self):
        snapshot = PERSONNEL["snapshot"]
        total = sum(d["count"] for d in snapshot["departments"])
        self.assertEqual(total, snapshot["total"])

    def test_department_percentages_are_consistent(self):
        snapshot = PERSONNEL["snapshot"]
        for dept in snapshot["departments"]:
            expected = round(dept["count"] / snapshot["total"] * 100, 1)
            self.assertAlmostEqual(dept["pct"], expected, places=1)

    def test_headcount_series_is_monotonic_and_ends_at_snapshot(self):
        series = PERSONNEL["headcount_trend"]
        years = [row["year"] for row in series]
        self.assertEqual(years, sorted(years))
        self.assertEqual(series[-1]["total"], PERSONNEL["snapshot"]["total"])

    def test_efficiency_keeps_two_calibres_apart(self):
        eff = PERSONNEL["efficiency"]
        rd = eff["rd_headcount"]
        self.assertNotEqual(
            rd["confirmed"],
            rd["alt_headcount"],
            "the point of this panel is that two calibres disagree; collapsing them hides it",
        )
        self.assertTrue(rd["confirmed_note"])
        self.assertTrue(rd["alt_note"])

    def test_estimated_sales_headcount_matches_ratio(self):
        sales = PERSONNEL["efficiency"]["sales"]
        total = PERSONNEL["efficiency"]["per_capita_revenue"]["total_headcount"]
        expected = round(sales["ratio_pct"] / 100 * total)
        self.assertAlmostEqual(sales["headcount_estimated"], expected, delta=1)

    def test_events_have_stable_ids_and_dates(self):
        ids = [event["id"] for event in PERSONNEL["events"]]
        self.assertEqual(len(ids), len(set(ids)))
        for event in PERSONNEL["events"]:
            self.assertRegex(event["date"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertIn(event["type"], {"join", "leave", "promote", "transfer"})
            self.assertGreaterEqual(event["conf"], 0.0)
            self.assertLessEqual(event["conf"], 1.0)


class JobsContract(unittest.TestCase):
    def test_top_level_keys_used_by_page(self):
        for key in ("meta", "sources", "job_postings_trend", "current", "employee_flow", "employee_count_cross"):
            self.assertIn(key, JOBS)

    def test_job_type_breakdown_sums_to_total(self):
        current = JOBS["current"]
        self.assertEqual(sum(current["by_type"].values()), current["total"])

    def test_employee_flow_arithmetic(self):
        flow = JOBS["employee_flow"]
        self.assertEqual(flow["hired_6m"] - flow["departed_6m"], flow["net_6m"])


class DisclosureBoundary(unittest.TestCase):
    """The dataset is synthetic. If a real issuer creeps back into the page or
    the data, the board starts making false attributions.

    The check is structural rather than a blocklist of names: this repo has no
    business naming any real issuer, so instead we assert that the data carries
    no corporate-suffix entity, no ticker other than the demo one, and that it
    declares itself synthetic.
    """

    CORPORATE_SUFFIXES = (" Ltd.", " Inc.", " Corp.", " GmbH", " S.p.A.", " Co.,")

    def test_no_corporate_entity_in_data(self):
        for name in ("personnel_data.js", "jobs_data.js"):
            text = (ROOT / "data" / name).read_text(encoding="utf-8")
            for suffix in self.CORPORATE_SUFFIXES:
                self.assertNotIn(suffix, text, f"corporate entity {suffix!r} in {name}")

    def test_single_demo_identity(self):
        self.assertEqual(PERSONNEL["meta"]["ticker"], JOBS["meta"].get("ticker", PERSONNEL["meta"]["ticker"]))
        self.assertEqual(PERSONNEL["meta"]["company"], JOBS["meta"]["company"])

    def test_data_declares_itself_synthetic(self):
        self.assertIn("合成", PERSONNEL["meta"]["source"])
        self.assertIn("合成", JOBS["meta"]["source"])


if __name__ == "__main__":
    unittest.main()
