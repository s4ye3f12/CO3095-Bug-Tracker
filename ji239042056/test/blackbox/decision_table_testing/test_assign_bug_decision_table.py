import unittest

from source.bug_workflow import MAX_WORKLOAD
from ji239042056.test.assign_bug_base import AssignBugBase

# This table allows every mix of priority and workload to be tested and each
# rule (R1 to R6) has its own test below

# Rule                              | R1  | R2  | R3  | R4  | R5  | R6
# ----------------------------------|-----|-----|-----|-----|-----|-----
# Priority is high or urgent        | No  | No  | No  | Yes | Yes | Yes
# Developers at the workload limit  | 0   | 1   | all | 0   | 1   | all
# ----------------------------------|-----|-----|-----|-----|-----|-----
# Assign to least-loaded developer  | X   | X   |     | X   | X   | X
# Reject, everyone is full          |     |     | X   |     |     |


class TestAssignBugDecisionTable(AssignBugBase):
    """US13 - decision table tests for assign_bug, priority vs workload."""

    def check_rule(self, priorities, amy_work, ben_work, expected):
        # expected is a username or None if the bug should be rejected
        for priority in priorities:
            with self.subTest(priority=priority):
                # this resets everything so each priority starts fresh
                self.setUp()
                self.bug.priority = priority
                self.give_work("amy", amy_work)
                self.give_work("ben", ben_work)
                if expected is None:
                    self.assert_rejected("maximum workload")
                else:
                    self.assert_assigned(expected)

    # Technique: decision table - R1, normal priority and nobody is full
    def test_rule_1(self):
        self.check_rule(["low", "medium"], 2, 1, "ben")

    # Technique: decision table - R2, normal priority and one is full
    def test_rule_2(self):
        self.check_rule(["low", "medium"], MAX_WORKLOAD, 1, "ben")

    # Technique: decision table - R3, normal priority and everyone is full
    def test_rule_3(self):
        self.check_rule(["low", "medium"], MAX_WORKLOAD + 1, MAX_WORKLOAD,
                        None)

    # Technique: decision table - R4, high priority and nobody is full
    def test_rule_4(self):
        self.check_rule(["high", "urgent"], 2, 1, "ben")

    # Technique: decision table - R5, high priority and one is full
    def test_rule_5(self):
        self.check_rule(["high", "urgent"], MAX_WORKLOAD, 1, "ben")

    # Technique: decision table - R6, high priority and everyone is full
    def test_rule_6(self):
        self.check_rule(["high", "urgent"], MAX_WORKLOAD + 1, MAX_WORKLOAD,
                        "ben")


if __name__ == "__main__":
    unittest.main()
