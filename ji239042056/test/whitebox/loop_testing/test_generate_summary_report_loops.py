import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.summary_report_base import SummaryReportBase


# There is no maximum number of bugs, so n = 5 is used. The values loop in
# group_records always runs once for each severity or status.
class TestGenerateSummaryReportLoops(SummaryReportBase):
    """US20 - loop testing tests for generate_summary_report."""

    def check_bugs(self, count):
        for _ in range(count):
            self.add_bug()
        report = self.report()
        self.assertEqual(report["totals"]["total"], count)
        self.assertEqual(report["groups"]["status"]["Open"]["count"], count)

    def check_hours(self, count):
        # the times are 1 hour, 2 hours and so on
        records = [(None, hours) for hours in range(1, count + 1)]
        expected = (count + 1) / 2 if count else None
        self.assertEqual(BugWorkflow.average_hours(records), expected)

    def check_skipped(self, count):
        for _ in range(count):
            self.add_bug(created_at="bad")
        self.add_bug()
        report = self.report(date_from="2026-01-01")
        self.assertEqual(report["skipped"], count)
        self.assertEqual(report["totals"]["total"], 1)

    # Technique: loop testing - bugs loop, skipped
    def test_bugs_skip(self):
        self.check_bugs(0)

    # Technique: loop testing - bugs loop, 1 iteration
    def test_bugs_one(self):
        self.check_bugs(1)

    # Technique: loop testing - bugs loop, 2 iterations
    def test_bugs_two(self):
        self.check_bugs(2)

    # Technique: loop testing - bugs loop, n - 1 = 4 iterations
    def test_bugs_n_minus_1(self):
        self.check_bugs(4)

    # Technique: loop testing - bugs loop, n = 5 iterations
    def test_bugs_n(self):
        self.check_bugs(5)

    # Technique: loop testing - bugs loop, n + 1 = 6 iterations
    def test_bugs_n_plus_1(self):
        self.check_bugs(6)

    # Technique: loop testing - records loop in average_hours, skipped
    def test_hours_skip(self):
        self.check_hours(0)

    # Technique: loop testing - records loop in average_hours, 1 iteration
    def test_hours_one(self):
        self.check_hours(1)

    # Technique: loop testing - records loop in average_hours, 2 iterations
    def test_hours_two(self):
        self.check_hours(2)

    # Technique: loop testing - records loop in average_hours, n - 1 = 4
    # iterations
    def test_hours_n_minus_1(self):
        self.check_hours(4)

    # Technique: loop testing - records loop in average_hours, n = 5 iterations
    def test_hours_n(self):
        self.check_hours(5)

    # Technique: loop testing - records loop in average_hours, n + 1 = 6
    # iterations
    def test_hours_n_plus_1(self):
        self.check_hours(6)

    # Technique: loop testing - bugs loop ending early with 'continue', skipped
    def test_skipped_skip(self):
        self.check_skipped(0)

    # Technique: loop testing - bugs loop ending early with 'continue', 1
    # iteration
    def test_skipped_one(self):
        self.check_skipped(1)

    # Technique: loop testing - bugs loop ending early with 'continue', 2
    # iterations
    def test_skipped_two(self):
        self.check_skipped(2)

    # Technique: loop testing - bugs loop ending early with 'continue', n - 1 =
    # 4 iterations
    def test_skipped_n_minus_1(self):
        self.check_skipped(4)

    # Technique: loop testing - bugs loop ending early with 'continue', n = 5
    # iterations
    def test_skipped_n(self):
        self.check_skipped(5)

    # Technique: loop testing - bugs loop ending early with 'continue', n + 1 =
    # 6 iterations
    def test_skipped_n_plus_1(self):
        self.check_skipped(6)

    # Technique: loop testing - groups loop, 1 iteration and then 2, which is
    # the maximum
    def test_groups(self):
        for group_by, fields in [("status", ["status"]),
                                 ("both", ["severity", "status"])]:
            with self.subTest(group_by=group_by):
                self.assertEqual(
                    list(self.report(group_by=group_by)["groups"]), fields)


if __name__ == "__main__":
    unittest.main()
