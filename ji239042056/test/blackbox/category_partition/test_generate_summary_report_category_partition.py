import unittest

from ji239042056.test.summary_report_base import SummaryReportBase


# The frames are numbered in the same order as the choices in
# generate_summary_report.txt
class TestGenerateSummaryCategoryPartition(SummaryReportBase):
    """US20 - category partition tests for generate_summary_report."""

    def assert_one_open(self, report):
        self.assertEqual(report["totals"],
                         {"total": 1, "open": 1, "resolved": 0,
                          "average_hours": None})

    def assert_one_resolved(self, report):
        self.assertEqual(report["totals"],
                         {"total": 1, "open": 0, "resolved": 1,
                          "average_hours": 6.0})

    def assert_no_average(self):
        # the bug is still counted, but it has no resolution time
        report = self.report()
        self.assertEqual((report["totals"]["resolved"], report["skipped"]),
                         (1, 1))
        self.assertIsNone(report["totals"]["average_hours"])

    # Technique: category partition - frame 1 <error>, User account = not found
    def test_frame_1(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: category partition - frame 2 <error>, User account =
    # deactivated
    def test_frame_2(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: category partition - frame 3 <error>, User account = locked
    def test_frame_3(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: category partition - frame 4 <error>, User role = cannot view
    # reports
    def test_frame_4(self):
        self.user.role = "tester"
        self.assert_rejected("Your role cannot")

    # Technique: category partition - frame 5 <error>, Bugs = not a list
    def test_frame_5(self):
        self.bugs = {}
        self.assert_rejected("Bugs must be a list")

    # Technique: category partition - frame 6 <single>, Bugs = empty list
    def test_frame_6(self):
        report = self.report()
        self.assertEqual(report["totals"],
                         {"total": 0, "open": 0, "resolved": 0,
                                            "average_hours": None})
        self.assertEqual(report["skipped"], 0)

    # Technique: category partition - frame 7 <error>, Group by = not in the
    # list
    def test_frame_7(self):
        self.assert_rejected("Group by must be", group_by="priority")

    # Technique: category partition - frame 8 <error>, Date range = not a date
    def test_frame_8(self):
        self.assert_rejected("From date is not a valid date",
                             date_from="today")

    # Technique: category partition - frame 9 <error>, Date range = from date
    # is after the to date
    def test_frame_9(self):
        self.assert_rejected("From date cannot be after",
                             date_from="2026-01-02", date_to="2026-01-01")

    # Technique: category partition - frame 10 <single>, Date range = only a
    # from date
    def test_frame_10(self):
        self.add_bug(created_at="2026-01-09T12:00:00")
        self.add_bug()
        self.assertEqual(self.total(date_from="2026-01-10"), 1)

    # Technique: category partition - frame 11 <single>, Date range = only a to
    # date
    def test_frame_11(self):
        self.add_bug()
        self.add_bug(created_at="2026-01-11T12:00:00")
        self.assertEqual(self.total(date_to="2026-01-10"), 1)

    # Technique: category partition - frame 12 <single>, Bug = created date is
    # not valid
    def test_frame_12(self):
        self.add_bug(created_at="bad")
        report = self.report(date_from="2026-01-01")
        self.assertEqual((report["totals"]["total"], report["skipped"]),
                         (0, 1))

    # Technique: category partition - frame 13 <single>, Bug = finished without
    # a resolved date
    def test_frame_13(self):
        self.add_resolved(None)
        self.assert_no_average()

    # Technique: category partition - frame 14 <single>, Bug = resolved before
    # it was created
    def test_frame_14(self):
        self.add_resolved("2026-01-09T12:00:00")
        self.assert_no_average()

    # Technique: category partition - frame 15, User account = working, User
    # role = can view reports, Bugs = list with a bug, Group by = severity,
    # Date range = none, Bug = unfinished
    def test_frame_15(self):
        self.add_bug()
        report = self.report(group_by="severity")
        self.assertEqual(list(report["groups"]), ["severity"])
        self.assert_one_open(report)

    # Technique: category partition - frame 16, User account = working, User
    # role = can view reports, Bugs = list with a bug, Group by = severity,
    # Date range = none, Bug = finished
    def test_frame_16(self):
        self.add_resolved("2026-01-10T18:00:00")
        report = self.report(group_by="severity")
        self.assertEqual(list(report["groups"]), ["severity"])
        self.assert_one_resolved(report)

    # Technique: category partition - frame 17, User account = working, User
    # role = can view reports, Bugs = list with a bug, Group by = severity,
    # Date range = both dates, Bug = unfinished
    def test_frame_17(self):
        self.add_bug()
        self.add_bug(created_at="2026-02-01T12:00:00")
        report = self.report(group_by="severity",
                             date_from="2026-01-01", date_to="2026-01-31")
        self.assertEqual(list(report["groups"]), ["severity"])
        self.assert_one_open(report)

    # Technique: category partition - frame 18, User account = working, User
    # role = can view reports, Bugs = list with a bug, Group by = severity,
    # Date range = both dates, Bug = finished
    def test_frame_18(self):
        self.add_resolved("2026-01-10T18:00:00")
        self.add_bug(created_at="2026-02-01T12:00:00")
        report = self.report(group_by="severity",
                             date_from="2026-01-01", date_to="2026-01-31")
        self.assertEqual(list(report["groups"]), ["severity"])
        self.assert_one_resolved(report)

    # Technique: category partition - frame 19, User account = working, User
    # role = can view reports, Bugs = list with a bug, Group by = status, Date
    # range = none, Bug = unfinished
    def test_frame_19(self):
        self.add_bug()
        report = self.report(group_by="status")
        self.assertEqual(list(report["groups"]), ["status"])
        self.assert_one_open(report)

    # Technique: category partition - frame 20, User account = working, User
    # role = can view reports, Bugs = list with a bug, Group by = status, Date
    # range = none, Bug = finished
    def test_frame_20(self):
        self.add_resolved("2026-01-10T18:00:00")
        report = self.report(group_by="status")
        self.assertEqual(list(report["groups"]), ["status"])
        self.assert_one_resolved(report)

    # Technique: category partition - frame 21, User account = working, User
    # role = can view reports, Bugs = list with a bug, Group by = status, Date
    # range = both dates, Bug = unfinished
    def test_frame_21(self):
        self.add_bug()
        self.add_bug(created_at="2026-02-01T12:00:00")
        report = self.report(group_by="status",
                             date_from="2026-01-01", date_to="2026-01-31")
        self.assertEqual(list(report["groups"]), ["status"])
        self.assert_one_open(report)

    # Technique: category partition - frame 22, User account = working, User
    # role = can view reports, Bugs = list with a bug, Group by = status, Date
    # range = both dates, Bug = finished
    def test_frame_22(self):
        self.add_resolved("2026-01-10T18:00:00")
        self.add_bug(created_at="2026-02-01T12:00:00")
        report = self.report(group_by="status",
                             date_from="2026-01-01", date_to="2026-01-31")
        self.assertEqual(list(report["groups"]), ["status"])
        self.assert_one_resolved(report)

    # Technique: category partition - frame 23, User account = working, User
    # role = can view reports, Bugs = list with a bug, Group by = severity and
    # status, Date range = none, Bug = unfinished
    def test_frame_23(self):
        self.add_bug()
        report = self.report(group_by="both")
        self.assertEqual(list(report["groups"]), ["severity", "status"])
        self.assert_one_open(report)

    # Technique: category partition - frame 24, User account = working, User
    # role = can view reports, Bugs = list with a bug, Group by = severity and
    # status, Date range = none, Bug = finished
    def test_frame_24(self):
        self.add_resolved("2026-01-10T18:00:00")
        report = self.report(group_by="both")
        self.assertEqual(list(report["groups"]), ["severity", "status"])
        self.assert_one_resolved(report)

    # Technique: category partition - frame 25, User account = working, User
    # role = can view reports, Bugs = list with a bug, Group by = severity and
    # status, Date range = both dates, Bug = unfinished
    def test_frame_25(self):
        self.add_bug()
        self.add_bug(created_at="2026-02-01T12:00:00")
        report = self.report(group_by="both",
                             date_from="2026-01-01", date_to="2026-01-31")
        self.assertEqual(list(report["groups"]), ["severity", "status"])
        self.assert_one_open(report)

    # Technique: category partition - frame 26, User account = working, User
    # role = can view reports, Bugs = list with a bug, Group by = severity and
    # status, Date range = both dates, Bug = finished
    def test_frame_26(self):
        self.add_resolved("2026-01-10T18:00:00")
        self.add_bug(created_at="2026-02-01T12:00:00")
        report = self.report(group_by="both",
                             date_from="2026-01-01", date_to="2026-01-31")
        self.assertEqual(list(report["groups"]), ["severity", "status"])
        self.assert_one_resolved(report)


if __name__ == "__main__":
    unittest.main()
