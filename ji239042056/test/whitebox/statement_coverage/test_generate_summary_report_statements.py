import unittest

from ji239042056.test.summary_report_base import SummaryReportBase


class TestGenerateSummaryReportStatements(SummaryReportBase):
    """US20 - statement coverage tests for generate_summary_report."""

    # Technique: statement coverage - runs the "User not found" line
    def test_user_not_found(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: statement coverage - runs the "account has been deactivated"
    # line
    def test_user_deactivated(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: statement coverage - runs the "account is locked" line
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: statement coverage - runs the "Your role cannot" line
    def test_role_not_allowed(self):
        self.user.role = "tester"
        self.assert_rejected("Your role cannot")

    # Technique: statement coverage - runs the error lines for the bugs and
    # group by
    def test_value_errors(self):
        self.assert_rejected("Group by must be", group_by="priority")
        self.bugs = {}
        self.assert_rejected("Bugs must be a list")

    # Technique: statement coverage - runs the lines that skip a bug with a
    # created date that is not valid
    def test_created_date_not_valid(self):
        self.add_bug(created_at="bad")
        self.assertEqual(self.report(date_from="2026-01-01")["skipped"], 1)

    # Technique: statement coverage - runs 'continue' for a bug outside the
    # period
    def test_outside_period(self):
        self.add_bug()
        self.assertEqual(self.total(date_from="2026-01-11"), 0)

    # Technique: statement coverage - runs both 'return None' lines in
    # resolution_hours and the line that counts the bug as skipped
    def test_resolution_time_missing(self):
        self.add_resolved(None)
        self.add_resolved("2026-01-09T12:00:00")
        report = self.report()
        self.assertEqual(report["skipped"], 2)
        self.assertIsNone(report["totals"]["average_hours"])

    # Technique: statement coverage - runs the lines that work out the hours,
    # the average and the groups
    def test_average(self):
        self.add_resolved("2026-01-10T14:00:00")
        self.add_bug()
        report = self.report()
        self.assertEqual(report["totals"], {"total": 2, "open": 1,
                                            "resolved": 1,
                                            "average_hours": 2.0})
        self.assertEqual(report["groups"]["status"]["Resolved"],
                         {"count": 1, "average_hours": 2.0})


if __name__ == "__main__":
    unittest.main()
