# US20 - Summary report, generate_summary_report
# White-box technique: Concolic Testing

import unittest

from ji239042056.test.summary_report_base import SummaryReportBase


# The short names, such as USER_OK, are explained in
# symbolic_execution/generate_summary_report_paths.txt
class TestGenerateSummaryReportConcolic(SummaryReportBase):

    # Run 1: starting input, one Resolved bug that took 24 hours, path
    # constraint: USER_OK AND isinstance(bugs, list) AND group_by in
    # list(REPORT_GROUPS) AND read_date_range(date_from) works AND for bug in
    # bugs runs once AND matches_dates(bug) works AND in_period AND bug.status
    # in FINISHED_STATUSES AND hours is not None
    def test_run_1(self):
        self.add_resolved("2026-01-11T12:00:00")
        report = self.report()
        self.assertEqual(report["totals"]["total"], 1)
        self.assertEqual(report["skipped"], 0)
        self.assertEqual(report["totals"]["average_hours"], 24.0)

    # Run 2: flips "hours is not None" from run 1, new path constraint: USER_OK
    # AND isinstance(bugs, list) AND group_by in list(REPORT_GROUPS) AND
    # read_date_range(date_from) works AND for bug in bugs runs once AND
    # matches_dates(bug) works AND in_period AND bug.status in
    # FINISHED_STATUSES AND hours is None
    def test_run_2(self):
        self.add_resolved("2026-01-09T12:00:00")
        report = self.report()
        self.assertEqual(report["totals"]["total"], 1)
        self.assertEqual(report["skipped"], 1)
        self.assertIsNone(report["totals"]["average_hours"])

    # Run 3: flips "bug.status in FINISHED_STATUSES" from run 1, new path
    # constraint: USER_OK AND isinstance(bugs, list) AND group_by in
    # list(REPORT_GROUPS) AND read_date_range(date_from) works AND for bug in
    # bugs runs once AND matches_dates(bug) works AND in_period AND bug.status
    # not in FINISHED_STATUSES
    def test_run_3(self):
        self.add_bug()
        report = self.report()
        self.assertEqual(report["totals"]["total"], 1)
        self.assertEqual(report["skipped"], 0)
        self.assertEqual(report["totals"]["open"], 1)

    # Run 4: flips "in_period" from run 1, new path constraint: USER_OK AND
    # isinstance(bugs, list) AND group_by in list(REPORT_GROUPS) AND
    # read_date_range(date_from) works AND for bug in bugs runs once AND
    # matches_dates(bug) works AND not in_period
    def test_run_4(self):
        self.add_bug()
        report = self.report(date_from="2026-01-11")
        self.assertEqual(report["totals"]["total"], 0)
        self.assertEqual(report["skipped"], 0)

    # Run 5: flips "matches_dates(bug) works" from run 1, new path constraint:
    # USER_OK AND isinstance(bugs, list) AND group_by in list(REPORT_GROUPS)
    # AND read_date_range(date_from) works AND for bug in bugs runs once AND
    # matches_dates(bug) raises
    def test_run_5(self):
        self.add_bug(created_at="10/01/2026")
        report = self.report(date_from="2026-01-01")
        self.assertEqual(report["totals"]["total"], 0)
        self.assertEqual(report["skipped"], 1)

    # Run 6: flips "for bug in bugs runs once" from run 1, new path constraint:
    # USER_OK AND isinstance(bugs, list) AND group_by in list(REPORT_GROUPS)
    # AND read_date_range(date_from) works AND for bug in bugs runs 0 times
    def test_run_6(self):
        report = self.report()
        self.assertEqual(report["totals"]["total"], 0)
        self.assertEqual(report["skipped"], 0)

    # Run 7: flips "read_date_range(date_from) works" from run 1, new path
    # constraint: USER_OK AND isinstance(bugs, list) AND group_by in
    # list(REPORT_GROUPS) AND read_date_range(date_from) raises
    def test_run_7(self):
        self.assert_rejected("To date is not a valid date",
                             date_to="2026-02-30")

    # Run 8: flips "group_by in list(REPORT_GROUPS)" from run 1, new path
    # constraint: USER_OK AND isinstance(bugs, list) AND group_by not in
    # list(REPORT_GROUPS)
    def test_run_8(self):
        self.assert_rejected("Group by must be", group_by="all")

    # Run 9: flips "isinstance(bugs, list)" from run 1, new path constraint:
    # USER_OK AND not isinstance(bugs, list)
    def test_run_9(self):
        self.bugs = None
        self.assert_rejected("Bugs must be a list")

    # Run 10: flips "user.role in REPORT_ROLES" from run 1, new path
    # constraint: user is not None AND user.active AND not user.locked AND
    # user.role not in REPORT_ROLES
    def test_run_10(self):
        self.user.role = "developer"
        self.assert_rejected("Your role cannot")

    # Run 11: flips "not user.locked" from run 1, new path constraint: user is
    # not None AND user.active AND user.locked
    def test_run_11(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Run 12: flips "user.active" from run 1, new path constraint: user is not
    # None AND not user.active
    def test_run_12(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Run 13: flips "user is not None" from run 1, new path constraint: user is
    # None
    def test_run_13(self):
        self.user = None
        self.assert_rejected("User not found")


if __name__ == "__main__":
    unittest.main()
