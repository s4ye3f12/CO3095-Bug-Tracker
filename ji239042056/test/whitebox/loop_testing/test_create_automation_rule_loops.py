import unittest

from source.constants import PRIORITIES
from source.bug_workflow import BugWorkflow
from ji239042056.test.automation_rules_base import AutomationRulesBase


# n is 4 for the choices because there are 4 priorities. The other loops have
# no maximum, so n = 5 is used for them.
class TestCreateAutomationRuleLoops(AutomationRulesBase):
    """US18 - loop testing tests for create_automation_rule."""

    def check_names(self, count):
        for number in range(count):
            self.create("Rule " + str(number))
        self.create("New")
        self.assertEqual(len(self.rules), count + 1)
        if count:
            self.assert_create_error("already exists",
                                     name="Rule " + str(count - 1))

    def check_conditions(self, count):
        conditions = [self.condition("component", "==", str(number))
                      for number in range(count)]
        rule = self.create("One", conditions=conditions)
        self.assertEqual(rule["conditions"], conditions)
        if count:
            # the last condition is still checked
            conditions[-1]["value"] = ""
            self.assert_create_error("Condition value", name="Two",
                                     conditions=conditions)

    def check_actions(self, count):
        actions = [self.action("add_tag", str(number))
                   for number in range(count)]
        rule = self.create("One", actions=actions)
        self.assertEqual(rule["actions"], actions)
        # the last action is still checked
        actions[-1]["value"] = ""
        self.assert_create_error("Action value", name="Two", actions=actions)

    def check_choices(self, count):
        # there are 4 priorities, so the fifth one is a repeat
        values = (PRIORITIES + ["low"])[:count]
        condition = self.condition("priority", "in", values)
        self.assertEqual(BugWorkflow.check_condition(condition), condition)
        values[-1] = "soon"
        self.assert_create_error("not a valid priority",
                                 conditions=[condition])

    # Technique: loop testing - existing rules loop, skipped
    def test_names_skip(self):
        self.check_names(0)

    # Technique: loop testing - existing rules loop, 1 iteration
    def test_names_one(self):
        self.check_names(1)

    # Technique: loop testing - existing rules loop, 2 iterations
    def test_names_two(self):
        self.check_names(2)

    # Technique: loop testing - existing rules loop, n - 1 = 4 iterations
    def test_names_n_minus_1(self):
        self.check_names(4)

    # Technique: loop testing - existing rules loop, n = 5 iterations
    def test_names_n(self):
        self.check_names(5)

    # Technique: loop testing - existing rules loop, n + 1 = 6 iterations
    def test_names_n_plus_1(self):
        self.check_names(6)

    # Technique: loop testing - conditions loop, skipped
    def test_conditions_skip(self):
        self.check_conditions(0)

    # Technique: loop testing - conditions loop, 1 iteration
    def test_conditions_one(self):
        self.check_conditions(1)

    # Technique: loop testing - conditions loop, 2 iterations
    def test_conditions_two(self):
        self.check_conditions(2)

    # Technique: loop testing - conditions loop, n - 1 = 4 iterations
    def test_conditions_n_minus_1(self):
        self.check_conditions(4)

    # Technique: loop testing - conditions loop, n = 5 iterations
    def test_conditions_n(self):
        self.check_conditions(5)

    # Technique: loop testing - conditions loop, n + 1 = 6 iterations
    def test_conditions_n_plus_1(self):
        self.check_conditions(6)

    # Technique: loop testing - actions loop, skipped because a rule needs an
    # action
    def test_actions_skip(self):
        self.assert_create_error("At least one action", actions=[])

    # Technique: loop testing - actions loop, 1 iteration
    def test_actions_one(self):
        self.check_actions(1)

    # Technique: loop testing - actions loop, 2 iterations
    def test_actions_two(self):
        self.check_actions(2)

    # Technique: loop testing - actions loop, n - 1 = 4 iterations
    def test_actions_n_minus_1(self):
        self.check_actions(4)

    # Technique: loop testing - actions loop, n = 5 iterations
    def test_actions_n(self):
        self.check_actions(5)

    # Technique: loop testing - actions loop, n + 1 = 6 iterations
    def test_actions_n_plus_1(self):
        self.check_actions(6)

    # Technique: loop testing - choices loop in check_condition, skipped
    # because an empty list is an error
    def test_choices_skip(self):
        self.assert_create_error("needs a list", conditions=[
            self.condition("priority", "in", [])])

    # Technique: loop testing - choices loop in check_condition, 1 iteration
    def test_choices_one(self):
        self.check_choices(1)

    # Technique: loop testing - choices loop in check_condition, 2 iterations
    def test_choices_two(self):
        self.check_choices(2)

    # Technique: loop testing - choices loop in check_condition, n - 1 = 3
    # iterations
    def test_choices_n_minus_1(self):
        self.check_choices(3)

    # Technique: loop testing - choices loop in check_condition, n = 4
    # iterations
    def test_choices_n(self):
        self.check_choices(4)

    # Technique: loop testing - choices loop in check_condition, n + 1 = 5
    # iterations
    def test_choices_n_plus_1(self):
        self.check_choices(5)


if __name__ == "__main__":
    unittest.main()
