# US20 - Summary report, generate_summary_report
# White-box technique: Symbolic Execution

import unittest

from ji239042056.test.summary_report_base import SummaryReportBase


# The path tree and the meaning of the short names, such as USER_OK, are in
# generate_summary_report_paths.txt
class TestGenerateSummaryReportSymbolic(SummaryReportBase):

    # Path 1: user is None
    def test_path_1(self):
        self.user = None
        self.assert_rejected("User not found")

    # Path 2: user is not None AND not user.active
    def test_path_2(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Path 3: user is not None AND user.active AND user.locked
    def test_path_3(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Path 4: user is not None AND user.active AND not user.locked AND
    # user.role not in REPORT_ROLES
    def test_path_4(self):
        self.user.role = "tester"
        self.assert_rejected("Your role cannot")

    # Path 5: USER_OK AND not isinstance(bugs, list)
    def test_path_5(self):
        self.bugs = {}
        self.assert_rejected("Bugs must be a list")

    # Path 6: USER_OK AND isinstance(bugs, list) AND group_by not in
    # list(REPORT_GROUPS)
    def test_path_6(self):
        self.assert_rejected("Group by must be", group_by="priority")

    # Path 7: USER_OK AND isinstance(bugs, list) AND group_by in
    # list(REPORT_GROUPS) AND read_date_range(date_from) raises
    def test_path_7(self):
        self.assert_rejected("To date is not a valid date", date_to="today")

    # Path 8: USER_OK AND isinstance(bugs, list) AND group_by in
    # list(REPORT_GROUPS) AND read_date_range(date_from) works AND for bug in
    # bugs runs 0 times
    def test_path_8(self):
        report = self.report()
        self.assertEqual(report["totals"]["total"], 0)
        self.assertEqual(report["skipped"], 0)

    # Path 9: USER_OK AND isinstance(bugs, list) AND group_by in
    # list(REPORT_GROUPS) AND read_date_range(date_from) works AND for bug in
    # bugs runs once AND matches_dates(bug) raises
    def test_path_9(self):
        self.add_bug(created_at="bad")
        report = self.report(date_from="2026-01-01")
        self.assertEqual(report["totals"]["total"], 0)
        self.assertEqual(report["skipped"], 1)

    # Path 10: USER_OK AND isinstance(bugs, list) AND group_by in
    # list(REPORT_GROUPS) AND read_date_range(date_from) works AND for bug in
    # bugs runs once AND matches_dates(bug) works AND not in_period
    def test_path_10(self):
        self.add_bug()
        report = self.report(date_from="2026-02-01")
        self.assertEqual(report["totals"]["total"], 0)
        self.assertEqual(report["skipped"], 0)

    # Path 11: USER_OK AND isinstance(bugs, list) AND group_by in
    # list(REPORT_GROUPS) AND read_date_range(date_from) works AND for bug in
    # bugs runs once AND matches_dates(bug) works AND in_period AND bug.status
    # in FINISHED_STATUSES AND hours is None
    def test_path_11(self):
        self.add_resolved(None)
        report = self.report()
        self.assertEqual(report["totals"]["total"], 1)
        self.assertEqual(report["skipped"], 1)
        self.assertIsNone(report["totals"]["average_hours"])

    # Path 12: USER_OK AND isinstance(bugs, list) AND group_by in
    # list(REPORT_GROUPS) AND read_date_range(date_from) works AND for bug in
    # bugs runs once AND matches_dates(bug) works AND in_period AND bug.status
    # in FINISHED_STATUSES AND hours is not None
    def test_path_12(self):
        self.add_resolved("2026-01-10T15:00:00")
        report = self.report()
        self.assertEqual(report["totals"]["total"], 1)
        self.assertEqual(report["skipped"], 0)
        self.assertEqual(report["totals"]["average_hours"], 3.0)

    # Path 13: USER_OK AND isinstance(bugs, list) AND group_by in
    # list(REPORT_GROUPS) AND read_date_range(date_from) works AND for bug in
    # bugs runs once AND matches_dates(bug) works AND in_period AND bug.status
    # not in FINISHED_STATUSES
    def test_path_13(self):
        self.add_bug()
        report = self.report()
        self.assertEqual(report["totals"]["total"], 1)
        self.assertEqual(report["skipped"], 0)
        self.assertEqual(report["totals"]["open"], 1)


if __name__ == "__main__":
    unittest.main()
