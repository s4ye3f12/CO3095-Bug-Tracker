import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.automation_rules_base import AutomationRulesBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestCreateAutomationRuleMutation(AutomationRulesBase):
    """US18 - mutation testing tests for create_automation_rule."""

    # Technique: mutation testing - COR, a 'not' is added to or removed from
    # each user check, and ROR, 'is None' changed to 'is not None'
    def test_user_checks(self):
        user = self.user
        self.user = None
        self.assert_create_error("User not found")
        self.user = user
        user.active = False
        self.assert_create_error("deactivated")
        user.active = True
        user.locked = True
        self.assert_create_error("locked")
        user.locked = False
        self.assertEqual(self.rules, [self.create()])

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the role
    # check
    def test_role_check(self):
        self.user.role = "tester"
        self.assert_create_error("Your role cannot")

    # Technique: mutation testing - ROR, 'len(value) > MAX_COMMENT_LENGTH'
    # changed to '>=', '<' or '==', and UOI, 500 changed by 1
    def test_comment_limit(self):
        for length in [499, 500]:
            with self.subTest(length=length):
                action = self.action("add_comment", "a" * length)
                self.assertEqual(BugWorkflow.check_action(action), action)
        for length in [501, 502]:
            with self.subTest(length=length):
                self.assert_create_error("character limit", actions=[
                    self.action("add_comment", "a" * length)])

    # Technique: mutation testing - COR, 'and' changed to 'or' in each action
    # check, and ROR, '==' changed to '!='
    def test_action_values(self):
        for action in [self.action("add_tag", "a" * 501),
                       self.action("set_priority", "escalate"),
                       self.action("notify", "assignee")]:
            with self.subTest(action=action):
                self.assertEqual(BugWorkflow.check_action(action), action)
        self.assert_create_error("Priority is not valid", actions=[
            self.action("set_priority", "assignee")])
        self.assert_create_error("Notify must be", actions=[
            self.action("notify", "escalate")])

    # Technique: mutation testing - AOR, 'PRIORITIES + [ESCALATE]' with either
    # list taken out
    def test_priority_values(self):
        for value in ["low", "escalate"]:
            with self.subTest(value=value):
                action = self.action("set_priority", value)
                self.assertEqual(BugWorkflow.check_action(action), action)

    # Technique: mutation testing - COR, 'or' changed to 'and' or a 'not'
    # removed in the text checks
    def test_text_values(self):
        for value in [5, " "]:
            with self.subTest(value=value):
                self.assert_create_error("Condition value is required",
                                         conditions=[
                                             self.condition(value=value)])
                self.assert_create_error("Action value is required", actions=[
                    self.action("add_tag", value)])

    # Technique: mutation testing - COR, 'or' changed to 'and' in the list
    # check, and ROR, 'in LIST_OPERATORS' changed to 'not in'
    def test_list_values(self):
        for value in ["low", []]:
            with self.subTest(value=value):
                self.assert_create_error("needs a list", conditions=[
                    self.condition("priority", "in", value)])
        for condition in [self.condition(operator="in", value=["low"]),
                          self.condition(operator="==", value="low")]:
            with self.subTest(condition=condition):
                self.assertEqual(BugWorkflow.check_condition(condition),
                                 condition)

    # Technique: mutation testing - COR, 'and' changed to 'or' in the allowed
    # values check, and ROR, 'is not None' changed to 'is None'
    def test_allowed_values(self):
        self.assert_create_error("not a valid severity", conditions=[
            self.condition("severity", "==", "urgent")])
        condition = self.condition("component", "==", "Login")
        self.assertEqual(BugWorkflow.check_condition(condition), condition)

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the
    # field, operator, action type and event
    def test_fixed_lists(self):
        self.assert_create_error("field is not valid", conditions=[
            self.condition("title")])
        self.assert_create_error("operator is not valid", conditions=[
            self.condition(operator="<")])
        self.assert_create_error("Action is not valid", actions=[
            self.action("delete")])
        self.assert_create_error("Event is not valid", event="deleted")

    # Technique: mutation testing - ROR, '==' changed to '!=' when names are
    # compared, and COR, a 'not' added to the blank check
    def test_names(self):
        self.assert_create_error("Rule name is required", name=" ")
        self.create("One")
        self.create("Two")
        self.assert_create_error("already exists", name="TWO")

    # Technique: mutation testing - ROR, 'conditions is None' changed to 'is
    # not None', and COR, the 'not' removed from 'not actions'
    def test_missing_lists(self):
        self.assertEqual(self.create("One")["conditions"], [])
        conditions = [self.condition()]
        rule = self.create("Two", conditions=conditions)
        self.assertEqual(rule["conditions"], conditions)
        self.assert_create_error("At least one action", actions=[])


if __name__ == "__main__":
    unittest.main()
