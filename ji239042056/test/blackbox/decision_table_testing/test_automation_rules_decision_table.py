import unittest

from ji239042056.test.automation_rules_base import AutomationRulesBase

# The rule has two conditions, a low priority and a high severity.
#
# Rule                            | R1  | R2  | R3  | R4  | R5
# --------------------------------|-----|-----|-----|-----|-----
# First condition is true         | Yes | Yes | Yes | No  | No
# Second condition is true        | Yes | Yes | No  | Yes | No
# Action would change something   | Yes | No  | any | any | any
# --------------------------------|-----|-----|-----|-----|-----
# Action is applied               | X   |     |     |     |
# Nothing changes                 |     | X   | X   | X   | X

# Each action and its value. set_change makes a bug the action would change,
# or one that already has the result
ACTIONS = [("set_priority", "high"), ("set_priority", "escalate"),
           ("assign_to", "dev"), ("add_tag", "late"),
           ("add_comment", "Please check"), ("notify", "watchers")]


class TestAutomationRulesDecisionTable(AutomationRulesBase):
    """US18 - decision table tests, conditions vs actions."""

    def set_change(self, action_type, value, changes):
        if changes:
            self.bug.watchers = ["sam"]
        elif action_type == "set_priority":
            self.bug.priority = "high" if value == "high" else "urgent"
        elif action_type == "assign_to":
            self.bug.assignee = "dev"
        elif action_type == "add_tag":
            self.bug.tags = ["Late"]
        elif action_type == "add_comment":
            self.bug.status = "Closed"

    def check_rule(self, first, second, changes, applied):
        for action_type, value in ACTIONS:
            for change in changes:
                with self.subTest(action=action_type, value=value,
                                  change=change):
                    self.setUp()
                    self.set_change(action_type, value, change)
                    # the condition uses the bug's own value when it is true
                    priority = self.bug.priority if first else "medium"
                    severity = "high" if second else "low"
                    self.create(
                        conditions=[self.condition("priority", "==",
                                                   priority),
                                    self.condition("severity", "==",
                                                   severity)],
                        actions=[self.action(action_type, value)])
                    if applied:
                        self.assertEqual([entry["action"]
                                          for entry in self.apply()],
                                         [action_type])
                        self.assertEqual(len(self.bug.history), 1)
                    else:
                        self.assert_nothing_applied()

    # Technique: decision table - R1, both conditions are true and the action
    # changes something
    def test_rule_1(self):
        self.check_rule(True, True, [True], True)

    # Technique: decision table - R2, both conditions are true but the action
    # would change nothing
    def test_rule_2(self):
        self.check_rule(True, True, [False], False)

    # Technique: decision table - R3, only the first condition is true
    def test_rule_3(self):
        self.check_rule(True, False, [True, False], False)

    # Technique: decision table - R4, only the second condition is true
    def test_rule_4(self):
        self.check_rule(False, True, [True, False], False)

    # Technique: decision table - R5, neither condition is true
    def test_rule_5(self):
        self.check_rule(False, False, [True, False], False)


if __name__ == "__main__":
    unittest.main()
