import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.summary_report_base import SummaryReportBase


# The frames are numbered in the same order as the choices in
# format_summary_report.txt
class TestFormatSummaryCategoryPartition(SummaryReportBase):
    """US20 - category partition tests for format_summary_report."""

    def lines(self, **options):
        report = self.report(**options)
        return BugWorkflow.format_summary_report(report).split("\n")

    def assert_shown(self, lines, expected):
        for line in expected:
            self.assertIn(line, lines)
        self.assertNotIn("skipped", lines[-1])

    # Technique: category partition - frame 1 <single>, Skipped bugs = one or
    # more
    def test_frame_1(self):
        self.add_resolved(None)
        self.assertEqual(self.lines()[-1],
                         "Bugs skipped because of their dates: 1")

    # Technique: category partition - frame 2, Date range = none, Groups =
    # status, Average resolution time = not available, Skipped bugs = none
    def test_frame_2(self):
        self.add_bug()
        lines = self.lines()
        self.assert_shown(lines, ["From: any date",
                                  "To: any date",
                                  "Average resolution time: not available",
                                  "By status:",
                                  "  Open: 1 (average: not available)"])
        self.assertNotIn("By severity:", lines)

    # Technique: category partition - frame 3, Date range = none, Groups =
    # status, Average resolution time = available, Skipped bugs = none
    def test_frame_3(self):
        self.add_resolved("2026-01-10T18:00:00")
        lines = self.lines()
        self.assert_shown(lines, ["From: any date",
                                  "To: any date",
                                  "Average resolution time: 6.0 hours",
                                  "By status:",
                                  "  Resolved: 1 (average: 6.0 hours)"])
        self.assertNotIn("By severity:", lines)

    # Technique: category partition - frame 4, Date range = none, Groups =
    # severity and status, Average resolution time = not available, Skipped
    # bugs = none
    def test_frame_4(self):
        self.add_bug()
        lines = self.lines(group_by="both")
        self.assert_shown(lines, ["From: any date",
                                  "To: any date",
                                  "Average resolution time: not available",
                                  "By status:",
                                  "  Open: 1 (average: not available)"])
        self.assertIn("By severity:", lines)

    # Technique: category partition - frame 5, Date range = none, Groups =
    # severity and status, Average resolution time = available, Skipped bugs =
    # none
    def test_frame_5(self):
        self.add_resolved("2026-01-10T18:00:00")
        lines = self.lines(group_by="both")
        self.assert_shown(lines, ["From: any date",
                                  "To: any date",
                                  "Average resolution time: 6.0 hours",
                                  "By status:",
                                  "  Resolved: 1 (average: 6.0 hours)"])
        self.assertIn("By severity:", lines)

    # Technique: category partition - frame 6, Date range = both dates, Groups
    # = status, Average resolution time = not available, Skipped bugs = none
    def test_frame_6(self):
        self.add_bug()
        lines = self.lines(date_from="2026-01-01", date_to="2026-01-31")
        self.assert_shown(lines, ["From: 2026-01-01",
                                  "To: 2026-01-31",
                                  "Average resolution time: not available",
                                  "By status:",
                                  "  Open: 1 (average: not available)"])
        self.assertNotIn("By severity:", lines)

    # Technique: category partition - frame 7, Date range = both dates, Groups
    # = status, Average resolution time = available, Skipped bugs = none
    def test_frame_7(self):
        self.add_resolved("2026-01-10T18:00:00")
        lines = self.lines(date_from="2026-01-01", date_to="2026-01-31")
        self.assert_shown(lines, ["From: 2026-01-01",
                                  "To: 2026-01-31",
                                  "Average resolution time: 6.0 hours",
                                  "By status:",
                                  "  Resolved: 1 (average: 6.0 hours)"])
        self.assertNotIn("By severity:", lines)

    # Technique: category partition - frame 8, Date range = both dates, Groups
    # = severity and status, Average resolution time = not available, Skipped
    # bugs = none
    def test_frame_8(self):
        self.add_bug()
        lines = self.lines(group_by="both",
                           date_from="2026-01-01", date_to="2026-01-31")
        self.assert_shown(lines, ["From: 2026-01-01",
                                  "To: 2026-01-31",
                                  "Average resolution time: not available",
                                  "By status:",
                                  "  Open: 1 (average: not available)"])
        self.assertIn("By severity:", lines)

    # Technique: category partition - frame 9, Date range = both dates, Groups
    # = severity and status, Average resolution time = available, Skipped bugs
    # = none
    def test_frame_9(self):
        self.add_resolved("2026-01-10T18:00:00")
        lines = self.lines(group_by="both",
                           date_from="2026-01-01", date_to="2026-01-31")
        self.assert_shown(lines, ["From: 2026-01-01",
                                  "To: 2026-01-31",
                                  "Average resolution time: 6.0 hours",
                                  "By status:",
                                  "  Resolved: 1 (average: 6.0 hours)"])
        self.assertIn("By severity:", lines)


if __name__ == "__main__":
    unittest.main()
