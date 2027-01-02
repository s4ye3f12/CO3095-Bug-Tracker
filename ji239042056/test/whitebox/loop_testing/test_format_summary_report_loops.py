import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.summary_report_base import SummaryReportBase


# n is 2 for the groups because a report has severity, status or both, so n - 1
# is the same as 1 and n is the same as 2. The values loop uses n = 5 because
# there are 5 statuses.
class TestFormatSummaryReportLoops(SummaryReportBase):
    """US20 - loop testing tests for format_summary_report."""

    def group_lines(self, groups):
        # the first 7 lines are the totals
        report = self.report()
        report["groups"] = groups
        return BugWorkflow.format_summary_report(report).split("\n")[7:]

    def check_fields(self, count):
        groups = {"field" + str(number): {} for number in range(count)}
        expected = []
        for name in groups:
            expected += ["", "By " + name + ":"]
        self.assertEqual(self.group_lines(groups), expected)

    def check_values(self, count):
        values = {"value" + str(number): {"count": number,
                                          "average_hours": None}
                  for number in range(count)}
        expected = ["  value" + str(number) + ": " + str(number)
                    + " (average: not available)" for number in range(count)]
        self.assertEqual(self.group_lines({"status": values}),
                         ["", "By status:"] + expected)

    # Technique: loop testing - groups loop, skipped
    def test_fields_skip(self):
        self.check_fields(0)

    # Technique: loop testing - groups loop, 1 iteration
    def test_fields_one(self):
        self.check_fields(1)

    # Technique: loop testing - groups loop, n = 2 iterations
    def test_fields_n(self):
        self.check_fields(2)

    # Technique: loop testing - groups loop, n + 1 = 3 iterations
    def test_fields_n_plus_1(self):
        self.check_fields(3)

    # Technique: loop testing - values loop, skipped
    def test_values_skip(self):
        self.check_values(0)

    # Technique: loop testing - values loop, 1 iteration
    def test_values_one(self):
        self.check_values(1)

    # Technique: loop testing - values loop, 2 iterations
    def test_values_two(self):
        self.check_values(2)

    # Technique: loop testing - values loop, n - 1 = 4 iterations
    def test_values_n_minus_1(self):
        self.check_values(4)

    # Technique: loop testing - values loop, n = 5 iterations
    def test_values_n(self):
        self.check_values(5)

    # Technique: loop testing - values loop, n + 1 = 6 iterations
    def test_values_n_plus_1(self):
        self.check_values(6)


if __name__ == "__main__":
    unittest.main()
