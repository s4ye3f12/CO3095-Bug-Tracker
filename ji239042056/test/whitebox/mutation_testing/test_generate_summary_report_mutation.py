import unittest

from ji239042056.test.summary_report_base import SummaryReportBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestGenerateSummaryReportMutation(SummaryReportBase):
    """US20 - mutation testing tests for generate_summary_report."""

    # Technique: mutation testing - COR, a 'not' is added to or removed from
    # each user check, and ROR, 'is None' changed to 'is not None'
    def test_user_checks(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found")
        self.user = user
        user.active = False
        self.assert_rejected("deactivated")
        user.active = True
        user.locked = True
        self.assert_rejected("locked")
        user.locked = False
        self.assertEqual(self.total(), 0)

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the role
    # check
    def test_role_check(self):
        self.user.role = "tester"
        self.assert_rejected("Your role cannot")

    # Technique: mutation testing - COR, the 'not' removed from the list check,
    # and ROR, 'not in' changed to 'in' for the group
    def test_value_checks(self):
        self.assert_rejected("Group by must be", group_by="priority")
        self.bugs = {}
        self.assert_rejected("Bugs must be a list")

    # Technique: mutation testing - AOR, 'resolved - created' changed to '+' or
    # '/ 3600' changed to '*', and ABS, the time made negative
    def test_hours(self):
        self.add_resolved("2026-01-10T13:30:00")
        self.assertEqual(self.report()["totals"]["average_hours"], 1.5)

    # Technique: mutation testing - AOR, 'sum(times) / len(times)' changed to
    # '*', '-' or '+', and UOI, the 2 decimal places changed by 1
    def test_average(self):
        for resolved_at in ["2026-01-10T13:00:00", "2026-01-10T13:00:00",
                            "2026-01-10T14:00:00"]:
            self.add_resolved(resolved_at)
        self.assertEqual(self.report()["totals"]["average_hours"], 1.33)

    # Technique: mutation testing - ROR, 'resolved < created' changed to '<=',
    # '>' or '=='
    def test_resolved_limit(self):
        self.add_resolved("2026-01-10T12:00:00")
        report = self.report()
        self.assertEqual(report["totals"]["average_hours"], 0.0)
        self.assertEqual(report["skipped"], 0)
        self.add_resolved("2026-01-10T11:59:59")
        self.add_resolved("2026-01-10T11:59:58")
        self.assertEqual(self.report()["skipped"], 2)

    # Technique: mutation testing - AOR, 'skipped + 1' changed to '-', '*' or
    # '/', in both places
    def test_skipped(self):
        for _ in range(2):
            self.add_bug(created_at="bad")
            self.add_resolved(None)
        self.assertEqual(self.report(date_to="2026-01-31")["skipped"], 4)

    # Technique: mutation testing - AOR, 'resolved + 1' or 'len(records) -
    # resolved' changed to another operator
    def test_totals(self):
        for _ in range(3):
            self.add_resolved("2026-01-10T13:00:00")
        for _ in range(2):
            self.add_bug()
        totals = self.report()["totals"]
        self.assertEqual((totals["total"], totals["open"],
                          totals["resolved"]), (5, 2, 3))

    # Technique: mutation testing - COR, the 'not' removed from 'not in_period'
    def test_period(self):
        self.add_bug()
        self.add_bug(created_at="2026-02-01T12:00:00")
        self.add_bug(created_at="2026-02-02T12:00:00")
        self.assertEqual(self.total(date_to="2026-01-31"), 1)

    # Technique: mutation testing - ROR, 'bug.status in FINISHED_STATUSES'
    # changed to 'not in', and '==' changed to '!=' in group_records
    def test_groups(self):
        self.add_resolved("2026-01-10T13:00:00", severity="low")
        self.add_bug(severity="high")
        groups = self.report(group_by="severity")["groups"]["severity"]
        self.assertEqual(groups["low"], {"count": 1, "average_hours": 1.0})
        self.assertEqual(groups["high"], {"count": 1, "average_hours": None})
        self.assertEqual(groups["medium"],
                         {"count": 0, "average_hours": None})


if __name__ == "__main__":
    unittest.main()
