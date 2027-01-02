import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.summary_report_base import SummaryReportBase


class TestFormatSummaryReportConditions(SummaryReportBase):
    """US20 - condition testing tests for format_summary_report."""

    def lines(self, **options):
        report = self.report(**options)
        return BugWorkflow.format_summary_report(report).split("\n")

    # Technique: condition testing - hours_text: 'hours is None' is true, then
    # false
    def test_hours_is_none(self):
        self.assertEqual(BugWorkflow.hours_text(None), "not available")
        self.assertEqual(BugWorkflow.hours_text(0.0), "0.0 hours")

    # Technique: condition testing - 'report["date_from"] or ...' has a date,
    # then no date
    def test_date_from(self):
        self.assertIn("From: 2026-01-01", self.lines(date_from="2026-01-01"))
        self.assertIn("From: any date", self.lines())

    # Technique: condition testing - 'report["date_to"] or ...' has a date,
    # then no date
    def test_date_to(self):
        self.assertIn("To: 2026-01-31", self.lines(date_to="2026-01-31"))
        self.assertIn("To: any date", self.lines())

    # Technique: condition testing - 'report["skipped"] > 0' is false, then
    # true
    def test_skipped(self):
        self.assertNotIn("skipped", self.lines()[-1])
        self.add_resolved(None)
        self.assertEqual(self.lines()[-1],
                         "Bugs skipped because of their dates: 1")


if __name__ == "__main__":
    unittest.main()
