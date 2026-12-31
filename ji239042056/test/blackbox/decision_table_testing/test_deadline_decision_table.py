import unittest

from ji239042056.test.deadline_base import DeadlineBase

# Every bug is checked 5 days after it was created, warning at half the time

# Rule                         | R1  | R2  | R3  | R4  | R5  | R6
# -----------------------------|-----|-----|-----|-----|-----|-----
# Status is Resolved or Closed | No  | No  | No  | No  | No  | Yes
# Priority                     | urg | hig | med | low | n/a | any
# -----------------------------|-----|-----|-----|-----|-----|-----
# Overdue                      | X   | X   |     |     |     |
# Due soon                     |     |     | X   |     |     |
# On track                     |     |     |     | X   |     |
# No deadline                  |     |     |     |     | X   |
# Completed                    |     |     |     |     |     | X

UNFINISHED = ["Open", "In Progress", "Reopened"]


class TestDeadlineDecisionTable(DeadlineBase):
    """US14 - decision table tests, priority vs status."""

    def check_rule(self, priorities, statuses, expected):
        for priority in priorities:
            for status in statuses:
                with self.subTest(priority=priority, status=status):
                    self.bug = self.make_bug(priority, status)
                    self.assertEqual(self.status_at("2026-01-06T09:00:00"),
                                     expected)

    # Technique: decision table - R1, unfinished and urgent
    def test_rule_1(self):
        self.check_rule(["urgent"], UNFINISHED, "Overdue")

    # Technique: decision table - R2, unfinished and high
    def test_rule_2(self):
        self.check_rule(["high"], UNFINISHED, "Overdue")

    # Technique: decision table - R3, unfinished and medium
    def test_rule_3(self):
        self.check_rule(["medium"], UNFINISHED, "Due soon")

    # Technique: decision table - R4, unfinished and low
    def test_rule_4(self):
        self.check_rule(["low"], UNFINISHED, "On track")

    # Technique: decision table - R5, unfinished without a known priority
    def test_rule_5(self):
        self.check_rule([None, "unknown"], UNFINISHED, "No deadline")

    # Technique: decision table - R6, finished with any priority
    def test_rule_6(self):
        self.check_rule(["urgent", "high", "medium", "low", None],
                        ["Resolved", "Closed"], "Completed")


if __name__ == "__main__":
    unittest.main()
