"""Automated checks for the deterministic PulseKit sample-data generator.

Run from the repository root:
    python3 -m unittest discover -s tests -v
"""

import csv
import importlib.util
import random
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
GENERATOR = ROOT / "scripts" / "generate_sample_data.py"
SPEC = importlib.util.spec_from_file_location("ninehats_sample_generator", GENERATOR)
generator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(generator)


class SampleDataGeneratorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp_dir = tempfile.TemporaryDirectory()
        random.seed(42)
        with patch.object(generator, "OUT", cls.temp_dir.name):
            generator.main()
        cls.data_dir = Path(cls.temp_dir.name)

    @classmethod
    def tearDownClass(cls):
        cls.temp_dir.cleanup()

    def read_csv(self, relative_path):
        path = self.data_dir / relative_path
        with path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            return reader.fieldnames, list(reader)

    def test_all_expected_csv_files_and_headers_exist(self):
        expected = {
            "google/campaign_daily.csv": [
                "date", "platform", "campaign", "status", "impressions",
                "clicks", "cost", "conversions", "conversion_value",
            ],
            "google/search_terms.csv": [
                "date", "campaign", "ad_group", "search_term", "impressions",
                "clicks", "cost", "conversions",
            ],
            "meta/campaign_daily.csv": [
                "date", "platform", "campaign", "status", "impressions",
                "clicks", "cost", "conversions", "conversion_value",
            ],
            "meta/ad_creative_daily.csv": [
                "date", "campaign", "ad_set", "ad", "impressions", "reach",
                "frequency", "clicks", "ctr_pct", "cpm", "spend",
                "conversions", "conversion_value",
            ],
            "meta/audience_overlap.csv": [
                "audience_a", "audience_b", "overlap_pct", "note",
            ],
            "budgets.csv": [
                "platform", "campaign", "monthly_budget_gbp", "flighting",
            ],
        }
        for path, headers in expected.items():
            with self.subTest(path=path):
                actual, rows = self.read_csv(path)
                self.assertEqual(actual, headers)
                self.assertTrue(rows, f"{path} should contain data rows")

    def test_daily_data_covers_exact_90_day_window(self):
        for path in (
            "google/campaign_daily.csv",
            "google/search_terms.csv",
            "meta/campaign_daily.csv",
            "meta/ad_creative_daily.csv",
        ):
            with self.subTest(path=path):
                _, rows = self.read_csv(path)
                dates = {date.fromisoformat(row["date"]) for row in rows}
                self.assertEqual(min(dates), generator.START)
                self.assertEqual(max(dates), generator.END)
                self.assertEqual(len(dates), generator.DAYS)

    def test_numeric_metrics_are_non_negative(self):
        numeric_columns = {
            "google/campaign_daily.csv": (
                "impressions", "clicks", "cost", "conversions", "conversion_value",
            ),
            "google/search_terms.csv": (
                "impressions", "clicks", "cost", "conversions",
            ),
            "meta/campaign_daily.csv": (
                "impressions", "clicks", "cost", "conversions",
            ),
            "meta/ad_creative_daily.csv": (
                "impressions", "reach", "frequency", "clicks", "ctr_pct",
                "cpm", "spend", "conversions", "conversion_value",
            ),
            "meta/audience_overlap.csv": ("overlap_pct",),
            "budgets.csv": ("monthly_budget_gbp",),
        }
        for path, columns in numeric_columns.items():
            _, rows = self.read_csv(path)
            for row_number, row in enumerate(rows, start=2):
                for column in columns:
                    with self.subTest(path=path, row=row_number, column=column):
                        self.assertGreaterEqual(float(row[column]), 0)

    def test_google_generic_cpa_rises_in_final_week(self):
        _, rows = self.read_csv("google/campaign_daily.csv")
        selected = [
            row for row in rows
            if row["campaign"] == "Search - Generic"
        ]
        def average_cpa(group):
            spend = sum(float(row["cost"]) for row in group)
            conversions = sum(int(row["conversions"]) for row in group)
            self.assertGreater(conversions, 0)
            return spend / conversions

        baseline = [row for row in selected
                    if (generator.END - date.fromisoformat(row["date"])).days >= 7]
        final_week = [row for row in selected
                      if (generator.END - date.fromisoformat(row["date"])).days < 7]
        self.assertGreater(average_cpa(final_week), average_cpa(baseline) * 1.2)

    def test_meta_broad_delivery_falls_in_final_three_days(self):
        _, rows = self.read_csv("meta/campaign_daily.csv")
        selected = [
            row for row in rows
            if row["campaign"] == "Prospecting - Broad"
        ]
        baseline = [
            float(row["cost"]) for row in selected
            if (generator.END - date.fromisoformat(row["date"])).days >= 3
        ]
        final_three = [
            float(row["cost"]) for row in selected
            if (generator.END - date.fromisoformat(row["date"])).days < 3
        ]
        self.assertTrue(baseline and final_three)
        self.assertLess(
            sum(final_three) / len(final_three),
            (sum(baseline) / len(baseline)) * 0.5,
        )

    def test_sarah_creative_shows_frequency_up_and_ctr_down(self):
        _, rows = self.read_csv("meta/ad_creative_daily.csv")
        selected = sorted(
            [row for row in rows if row["ad"] == "UGC-Video-Sarah"],
            key=lambda row: row["date"],
        )
        first = selected[0]
        last = selected[-1]
        self.assertGreater(float(last["frequency"]), float(first["frequency"]) + 1.0)
        self.assertLess(float(last["ctr_pct"]), float(first["ctr_pct"]) * 0.85)

    def test_new_irrelevant_search_terms_only_appear_in_final_three_days(self):
        _, rows = self.read_csv("google/search_terms.csv")
        target_terms = {
            "gym flooring for garage cheap",
            "protein powder deals",
            "fitness first careers",
        }
        matching = [row for row in rows if row["search_term"] in target_terms]
        self.assertTrue(matching)
        for row in matching:
            days_from_end = (generator.END - date.fromisoformat(row["date"])).days
            self.assertLess(days_from_end, 3)
            self.assertEqual(int(row["conversions"]), 0)

    def test_brand_campaign_is_budget_limited_and_audience_overlap_is_present(self):
        _, rows = self.read_csv("google/campaign_daily.csv")
        brand = [row for row in rows if row["campaign"] == "Search - Brand"]
        self.assertTrue(brand)
        weekdays = [
            row for row in brand
            if date.fromisoformat(row["date"]).weekday() < 5
        ]
        self.assertTrue(weekdays)
        self.assertTrue(all(float(row["cost"]) >= 40.0 * 0.95 for row in weekdays))
        self.assertGreaterEqual(
            sum(float(row["cost"]) for row in brand) / len(brand),
            40.0 * 0.85,
        )

        _, overlaps = self.read_csv("meta/audience_overlap.csv")
        nested = [
            row for row in overlaps
            if row["audience_a"] == "LAL 1% Purchasers"
            and row["audience_b"] == "LAL 5% Purchasers"
        ]
        self.assertEqual(len(nested), 1)
        self.assertGreaterEqual(float(nested[0]["overlap_pct"]), 60.0)


if __name__ == "__main__":
    unittest.main()
