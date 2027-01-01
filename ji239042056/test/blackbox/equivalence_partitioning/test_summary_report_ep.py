import json
import unittest

from ji239042056.test.summary_report_base import SummaryReportBase
from source.bug_workflow import BugWorkflow


class TestSummaryReportPartitions(SummaryReportBase):
    """US20 - equivalence partitioning tests for the summary report."""

    def add_examples(self):
        self.add_bug(severity="low")
        self.add_bug(severity="high", status="In Progress")
        self.add_resolved("2026-01-10T14:00:00", severity="high")
        self.add_resolved("2026-01-10T18:00:00", severity="high",
                          status="Closed")

    # Technique: equivalence partitioning - group_by is severity
    def test_group_by_severity(self):
        self.add_examples()
        self.assertEqual(self.report(group_by="severity")["groups"], {
            "severity": {
                "low": {"count": 1, "average_hours": None},
                "medium": {"count": 0, "average_hours": None},
                "high": {"count": 3, "average_hours": 4.0},
                "critical": {"count": 0, "average_hours": None}}})

    # Technique: equivalence partitioning - group_by is status
    def test_group_by_status(self):
        self.add_examples()
        self.assertEqual(self.report(group_by="status")["groups"], {
            "status": {
                "Open": {"count": 1, "average_hours": None},
                "In Progress": {"count": 1, "average_hours": None},
                "Resolved": {"count": 1, "average_hours": 2.0},
                "Closed": {"count": 1, "average_hours": 6.0},
                "Reopened": {"count": 0, "average_hours": None}}})

    # Technique: equivalence partitioning - group_by is both
    def test_group_by_both(self):
        self.add_examples()
        both = self.report(group_by="both")["groups"]
        self.assertEqual(both, {
            **self.report(group_by="severity")["groups"],
            **self.report(group_by="status")["groups"]})

    # Technique: equivalence partitioning - group_by is left out
    def test_default_group_by(self):
        self.assertEqual(list(self.report()["groups"]), ["status"])

    # Technique: equivalence partitioning - invalid group_by values
    def test_invalid_group_by(self):
        for group_by in ["priority", "Severity", "", None, ["status"]]:
            with self.subTest(group_by=group_by):
                self.assert_rejected("Group by must be", group_by=group_by)

    # Technique: equivalence partitioning - the totals do not depend on
    # group_by
    def test_totals(self):
        self.add_examples()
        for group_by in ["severity", "status", "both"]:
            with self.subTest(group_by=group_by):
                self.assertEqual(self.report(group_by=group_by)["totals"],
                                 {"total": 4, "open": 2, "resolved": 2,
                                  "average_hours": 4.0})

    # Technique: equivalence partitioning - every role, valid and invalid
    def test_roles(self):
        for role in ["project manager", "admin"]:
            with self.subTest(role=role):
                self.user.role = role
                self.assertEqual(self.total(), 0)
        for role in ["team member", "tester", "developer", "guest"]:
            with self.subTest(role=role):
                self.user.role = role
                self.assert_rejected("Your role cannot view reports")

    # Technique: equivalence partitioning - invalid accounts
    def test_invalid_accounts(self):
        self.user.active = False
        self.assert_rejected("deactivated")
        self.user.active = True
        self.user.locked = True
        self.assert_rejected("locked")
        self.user = None
        self.assert_rejected("User not found")

    # Technique: equivalence partitioning - bugs is not a list
    def test_bugs_not_a_list(self):
        for bugs in [None, {}, "BUG-1"]:
            with self.subTest(bugs=bugs):
                self.bugs = bugs
                self.assert_rejected("Bugs must be a list")

    # Technique: equivalence partitioning - invalid dates
    def test_invalid_dates(self):
        for date in ["10/01/2026", "2026-02-30", "", 20260110]:
            with self.subTest(date=date):
                self.assert_rejected("From date is not a valid date",
                                     date_from=date)
                self.assert_rejected("To date is not a valid date",
                                     date_to=date)

    # Technique: equivalence partitioning - no bugs at all, and bugs that are
    # all outside the period, both give an empty report
    def test_empty_report(self):
        for add_a_bug in [False, True]:
            with self.subTest(add_a_bug=add_a_bug):
                if add_a_bug:
                    self.add_bug()
                report = self.report(date_from="2027-01-01", group_by="both")
                self.assertEqual(report["totals"],
                                 {"total": 0, "open": 0, "resolved": 0,
                                  "average_hours": None})
                self.assertEqual(report["skipped"], 0)
                for groups in report["groups"].values():
                    for group in groups.values():
                        self.assertEqual(group, {"count": 0,
                                                 "average_hours": None})

    # Technique: equivalence partitioning - a created date that is not valid,
    # with a period and without one
    def test_invalid_created_date(self):
        self.add_bug(created_at="bad")
        report = self.report(date_from="2026-01-01")
        self.assertEqual((report["totals"]["total"], report["skipped"]),
                         (0, 1))
        report = self.report()
        self.assertEqual((report["totals"]["total"], report["skipped"]),
                         (1, 0))

    # Technique: equivalence partitioning - the report can be saved to JSON
    def test_report_after_json(self):
        self.add_examples()
        report = self.report(date_from="2026-01-01", group_by="both")
        self.assertEqual(json.loads(json.dumps(report)), report)

    # Technique: equivalence partitioning - the text for a full report
    def test_report_text(self):
        self.add_examples()
        self.add_resolved("bad", severity="low")
        text = BugWorkflow.format_summary_report(
            self.report(date_from="2026-01-01", group_by="severity"))
        self.assertEqual(text, "\n".join([
            "Bug summary report",
            "From: 2026-01-01",
            "To: any date",
            "Total bugs: 5",
            "Open bugs: 2",
            "Resolved or closed bugs: 3",
            "Average resolution time: 4.0 hours",
            "",
            "By severity:",
            "  low: 2 (average: not available)",
            "  medium: 0 (average: not available)",
            "  high: 3 (average: 4.0 hours)",
            "  critical: 0 (average: not available)",
            "",
            "Bugs skipped because of their dates: 1"]))

    # Technique: equivalence partitioning - the text when there are no bugs,
    # so nothing was skipped
    def test_empty_report_text(self):
        text = BugWorkflow.format_summary_report(
            self.report(date_to="2026-01-31", group_by="both"))
        self.assertIn("From: any date\nTo: 2026-01-31\nTotal bugs: 0", text)
        self.assertIn("By severity:", text)
        self.assertIn("By status:", text)
        self.assertNotIn("skipped", text)


if __name__ == "__main__":
    unittest.main()
