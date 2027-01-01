import unittest

from ji239042056.test.summary_report_base import SummaryReportBase

# Rule                              | R1  | R2  | R3  | R4  | R5
# ----------------------------------|-----|-----|-----|-----|-----
# Created in the period             | No  | Yes | Yes | Yes | Yes
# Status is Resolved or Closed      | any | No  | Yes | Yes | Yes
# Resolved date is a valid date     | any | any | No  | Yes | Yes
# Resolved on or after created date | any | any | -   | No  | Yes
# ----------------------------------|-----|-----|-----|-----|-----
# Counted as open                   |     | X   |     |     |
# Counted as resolved               |     |     | X   | X   | X
# Used in the average               |     |     |     |     | X
# Counted as skipped                |     |     | X   | X   |

UNRESOLVED = ["Open", "In Progress", "Reopened"]
FINISHED = ["Resolved", "Closed"]

VALID = "2026-01-10T15:00:00"
TOO_EARLY = "2026-01-09T12:00:00"
NOT_VALID = [None, "", "yesterday"]


class TestSummaryReportDecisionTable(SummaryReportBase):
    """US20 - decision table tests, resolved vs unresolved bugs."""

    def check_rule(self, statuses, resolved_dates, date_from="2026-01-10",
                   is_open=0, resolved=0, average=None, skipped=0):
        for status in statuses:
            for resolved_at in resolved_dates:
                with self.subTest(status=status, resolved_at=resolved_at):
                    self.bugs = []
                    self.add_resolved(resolved_at, status=status)
                    report = self.report(date_from=date_from)
                    self.assertEqual(report["totals"], {
                        "total": is_open + resolved, "open": is_open,
                        "resolved": resolved, "average_hours": average})
                    self.assertEqual(report["skipped"], skipped)
                    self.assertEqual(
                        report["groups"]["status"][status],
                        {"count": is_open + resolved,
                         "average_hours": average})

    # Technique: decision table - R1, created outside the period
    def test_rule_1(self):
        self.check_rule(UNRESOLVED + FINISHED, [VALID, TOO_EARLY] + NOT_VALID,
                        date_from="2026-01-11")

    # Technique: decision table - R2, unresolved with any resolved date
    def test_rule_2(self):
        self.check_rule(UNRESOLVED, [VALID, TOO_EARLY] + NOT_VALID, is_open=1)

    # Technique: decision table - R3, resolved without a valid date
    def test_rule_3(self):
        self.check_rule(FINISHED, NOT_VALID, resolved=1, skipped=1)

    # Technique: decision table - R4, resolved before it was created
    def test_rule_4(self):
        self.check_rule(FINISHED, [TOO_EARLY], resolved=1, skipped=1)

    # Technique: decision table - R5, resolved with valid dates
    def test_rule_5(self):
        self.check_rule(FINISHED, [VALID], resolved=1, average=3.0)

    # Technique: decision table - R2 to R5 together, only the R5 bug is used
    # in the average
    def test_rules_together(self):
        self.add_bug()
        self.add_resolved(None)
        self.add_resolved(TOO_EARLY)
        self.add_resolved(VALID)
        report = self.report()
        self.assertEqual(report["totals"], {"total": 4, "open": 1,
                                            "resolved": 3,
                                            "average_hours": 3.0})
        self.assertEqual(report["skipped"], 2)


if __name__ == "__main__":
    unittest.main()
