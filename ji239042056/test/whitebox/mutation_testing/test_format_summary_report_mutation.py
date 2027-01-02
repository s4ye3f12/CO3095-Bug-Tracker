import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.summary_report_base import SummaryReportBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestFormatSummaryReportMutation(SummaryReportBase):
    """US20 - mutation testing tests for format_summary_report."""

    def lines(self, **options):
        report = self.report(**options)
        return BugWorkflow.format_summary_report(report).split("\n")

    # Technique: mutation testing - ROR, 'skipped > 0' changed to '>=', '<' or
    # '==', and UOI, 0 changed to 1 or -1
    def test_skipped_limit(self):
        self.assertNotIn("skipped", self.lines()[-1])
        for count in [1, 2]:
            self.add_resolved(None)
            self.assertEqual(self.lines()[-1],
                             "Bugs skipped because of their dates: "
                             + str(count))

    # Technique: mutation testing - ROR, 'hours is None' changed to 'is not
    # None', and COR, 'not hours' used so 0 hours is missing
    def test_hours_text(self):
        self.assertEqual(BugWorkflow.hours_text(None), "not available")
        self.assertEqual(BugWorkflow.hours_text(0.0), "0.0 hours")
        self.assertEqual(BugWorkflow.hours_text(1.5), "1.5 hours")

    # Technique: mutation testing - COR, 'or' changed to 'and' for either date
    def test_dates(self):
        lines = self.lines(date_from="2026-01-01", date_to="2026-01-31")
        self.assertEqual(lines[1:3], ["From: 2026-01-01", "To: 2026-01-31"])
        self.assertEqual(self.lines()[1:3], ["From: any date", "To: any date"])


if __name__ == "__main__":
    unittest.main()
