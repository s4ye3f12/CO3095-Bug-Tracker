import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.summary_report_base import SummaryReportBase


class TestGenerateSummaryReportConditions(SummaryReportBase):
    """US20 - condition testing tests for generate_summary_report."""

    # Technique: condition testing - 'user is None' is true, then false
    def test_user_is_none(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found")
        self.user = user
        self.assertEqual(self.total(), 0)

    # Technique: condition testing - 'not user.active' is true, then false
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")
        self.user.active = True
        self.assertEqual(self.total(), 0)

    # Technique: condition testing - 'user.locked' is true, then false
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")
        self.user.locked = False
        self.assertEqual(self.total(), 0)

    # Technique: condition testing - 'user.role not in REPORT_ROLES' is true,
    # then false
    def test_role_not_allowed(self):
        role = self.user.role
        self.user.role = "tester"
        self.assert_rejected("Your role cannot")
        self.user.role = role
        self.assertEqual(self.total(), 0)

    # Technique: condition testing - 'not isinstance(bugs, list)' is true, then
    # false
    def test_bugs_not_a_list(self):
        self.bugs = {}
        self.assert_rejected("Bugs must be a list")
        self.bugs = []
        self.assertEqual(self.total(), 0)

    # Technique: condition testing - the group by check is true, then false
    def test_group_by(self):
        self.assert_rejected("Group by must be", group_by="priority")
        self.assertEqual(list(self.report(group_by="severity")["groups"]),
                         ["severity"])

    # Technique: condition testing - 'not in_period' is true, then false
    def test_in_period(self):
        self.add_bug()
        self.assertEqual(self.total(date_to="2026-01-09"), 0)
        self.assertEqual(self.total(date_to="2026-01-10"), 1)

    # Technique: condition testing - 'bug.status in FINISHED_STATUSES' is true,
    # then false
    def test_finished(self):
        self.add_resolved("2026-01-10T13:00:00", status="Closed")
        self.add_bug(status="Reopened", resolved_at="2026-01-10T13:00:00")
        totals = self.report()["totals"]
        self.assertEqual((totals["resolved"], totals["open"]), (1, 1))

    # Technique: condition testing - 'hours is None' and 'resolved < created'
    # are true, then false
    def test_hours_is_none(self):
        self.add_resolved("2026-01-10T11:00:00")
        self.assertEqual(self.report()["skipped"], 1)
        self.bugs.clear()
        self.add_resolved("2026-01-10T13:00:00")
        self.assertEqual(self.report()["skipped"], 0)

    # Technique: condition testing - average_hours: 'hours is not None' is
    # false so 'not times' is true, then both change
    def test_average_hours(self):
        self.assertIsNone(BugWorkflow.average_hours([(None, None)]))
        self.assertEqual(BugWorkflow.average_hours([(None, None),
                                                    (None, 3.0)]), 3.0)

    # Technique: condition testing - group_records: the field comparison is
    # true and false
    def test_group_records(self):
        self.add_bug(severity="low")
        self.add_bug(severity="high")
        self.assertEqual(self.counts("severity", group_by="severity"),
                         {"low": 1, "medium": 0, "high": 1, "critical": 0})


if __name__ == "__main__":
    unittest.main()
