import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.summary_report_base import SummaryReportBase


class TestSummaryReportBranches(SummaryReportBase):
    """US20 - branch coverage tests for the summary report functions."""

    # Technique: branch coverage - 'user is None' is true
    def test_user_is_none(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: branch coverage - 'not user.active' is true
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: branch coverage - 'user.locked' is true
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: branch coverage - REPORT_ROLES check is true
    def test_role_not_allowed(self):
        self.user.role = "tester"
        self.assert_rejected("Your role cannot")

    # Technique: branch coverage - list check is true
    def test_bugs_not_a_list(self):
        self.bugs = {}
        self.assert_rejected("Bugs must be a list")

    # Technique: branch coverage - REPORT_GROUPS check is true
    def test_group_by_not_valid(self):
        self.assert_rejected("Group by must be", group_by="bad")

    # Technique: branch coverage - the bugs loop runs 0 times
    def test_no_bugs(self):
        self.assertEqual(self.total(), 0)

    # Technique: branch coverage - the except branch for the created date
    def test_created_date_error(self):
        self.add_bug(created_at="bad")
        self.assertEqual(self.report(date_to="2026-01-10")["skipped"], 1)

    # Technique: branch coverage - 'not in_period' is true, then false
    def test_period(self):
        self.add_bug(created_at="2026-01-09T12:00:00")
        self.add_bug()
        self.assertEqual(self.total(date_from="2026-01-10"), 1)

    # Technique: branch coverage - FINISHED_STATUSES check is false, then true
    # with 'hours is None' both true and false
    def test_finished_branches(self):
        self.add_bug()
        self.add_resolved(None)
        self.add_resolved("2026-01-10T13:00:00")
        report = self.report()
        self.assertEqual(report["totals"], {"total": 3, "open": 1,
                                            "resolved": 2,
                                            "average_hours": 1.0})
        self.assertEqual(report["skipped"], 1)

    # Technique: branch coverage - every branch in resolution_hours
    def test_resolution_hours(self):
        bug = self.add_bug()
        for created_at, resolved_at, expected in [
                ("bad", "2026-01-10T13:00:00", None),
                ("2026-01-10T12:00:00", "bad", None),
                ("2026-01-10T12:00:00", "2026-01-10T11:00:00", None),
                ("2026-01-10T12:00:00", "2026-01-10T13:30:00", 1.5)]:
            with self.subTest(created_at=created_at, resolved_at=resolved_at):
                bug.created_at = created_at
                bug.resolved_at = resolved_at
                self.assertEqual(BugWorkflow.resolution_hours(bug), expected)

    # Technique: branch coverage - 'not times' is true and false, with hours
    # that are None left out
    def test_average_hours(self):
        bug = self.add_bug()
        self.assertIsNone(BugWorkflow.average_hours([]))
        self.assertIsNone(BugWorkflow.average_hours([(bug, None)]))
        self.assertEqual(BugWorkflow.average_hours(
            [(bug, 1), (bug, None), (bug, 1), (bug, 2)]), 1.33)

    # Technique: branch coverage - the check in group_records is true and
    # false
    def test_group_records(self):
        groups = BugWorkflow.group_records([(self.add_bug(), 2)], "severity")
        self.assertEqual(groups["high"], {"count": 1, "average_hours": 2.0})
        self.assertEqual(groups["low"], {"count": 0, "average_hours": None})

    # Technique: branch coverage - both returns in hours_text
    def test_hours_text(self):
        self.assertEqual(BugWorkflow.hours_text(None), "not available")
        self.assertEqual(BugWorkflow.hours_text(0.0), "0.0 hours")

    # Technique: branch coverage - format_summary_report with and without
    # dates, and the skipped check is false then true
    def test_format_branches(self):
        text = BugWorkflow.format_summary_report(self.report())
        self.assertIn("From: any date\nTo: any date", text)
        self.assertNotIn("skipped", text)
        self.add_resolved("bad")
        text = BugWorkflow.format_summary_report(
            self.report(date_from="2026-01-01", date_to="2026-01-31"))
        self.assertIn("From: 2026-01-01\nTo: 2026-01-31", text)
        self.assertIn("Bugs skipped because of their dates: 1", text)


if __name__ == "__main__":
    unittest.main()
