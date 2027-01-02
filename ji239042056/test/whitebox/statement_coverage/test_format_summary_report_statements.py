import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.summary_report_base import SummaryReportBase


class TestFormatSummaryReportStatements(SummaryReportBase):
    """US20 - statement coverage tests for format_summary_report."""

    def text(self, **options):
        return BugWorkflow.format_summary_report(self.report(**options))

    # Technique: statement coverage - runs both return lines in hours_text and
    # every line of a normal report
    def test_report_lines(self):
        self.add_resolved("2026-01-10T14:00:00")
        self.assertEqual(self.text(date_from="2026-01-01").split("\n"), [
            "Bug summary report",
            "From: 2026-01-01",
            "To: any date",
            "Total bugs: 1",
            "Open bugs: 0",
            "Resolved or closed bugs: 1",
            "Average resolution time: 2.0 hours",
            "",
            "By status:",
            "  Open: 0 (average: not available)",
            "  In Progress: 0 (average: not available)",
            "  Resolved: 1 (average: 2.0 hours)",
            "  Closed: 0 (average: not available)",
            "  Reopened: 0 (average: not available)"])

    # Technique: statement coverage - runs the lines that show how many bugs
    # were skipped
    def test_skipped_line(self):
        self.add_resolved(None)
        self.assertTrue(self.text().endswith(
            "\n\nBugs skipped because of their dates: 1"))


if __name__ == "__main__":
    unittest.main()
