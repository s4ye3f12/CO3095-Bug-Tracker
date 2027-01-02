import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.automation_rules_base import AutomationRulesBase


class TestCreateAutomationRuleConditions(AutomationRulesBase):
    """US18 - condition testing tests for create_automation_rule."""

    # Technique: condition testing - 'user is None' is true, then false
    def test_user_is_none(self):
        user = self.user
        self.user = None
        self.assert_create_error("User not found")
        self.user = user
        self.assertEqual(self.rules, [self.create()])

    # Technique: condition testing - 'not user.active' is true, then false
    def test_user_not_active(self):
        self.user.active = False
        self.assert_create_error("deactivated")
        self.user.active = True
        self.assertEqual(self.rules, [self.create()])

    # Technique: condition testing - 'user.locked' is true, then false
    def test_user_locked(self):
        self.user.locked = True
        self.assert_create_error("locked")
        self.user.locked = False
        self.assertEqual(self.rules, [self.create()])

    # Technique: condition testing - 'user.role not in RULE_ROLES' is true,
    # then false
    def test_role_not_allowed(self):
        role = self.user.role
        self.user.role = "tester"
        self.assert_create_error("Your role cannot")
        self.user.role = role
        self.assertEqual(self.rules, [self.create()])

    def assert_condition_error(self, message, **changes):
        with self.assertRaisesRegex(ValueError, message):
            BugWorkflow.check_condition(self.condition(**changes))

    def assert_action_error(self, message, action_type, value):
        with self.assertRaisesRegex(ValueError, message):
            BugWorkflow.check_action(self.action(action_type, value))

    # Technique: condition testing - the blank name check is true, then false
    def test_name_blank(self):
        self.assert_create_error("Rule name is required", name=" ")
        self.assertEqual(self.create("Rule")["name"], "Rule")

    # Technique: condition testing - the name comparison is false, then true
    def test_name_used(self):
        self.create("One")
        self.assertEqual(self.create("Two")["name"], "Two")
        self.assert_create_error("already exists", name="ONE")

    # Technique: condition testing - 'event not in NOTIFICATION_EVENTS' is
    # true, then false
    def test_event_not_valid(self):
        self.assert_create_error("Event is not valid", event="deleted")
        self.assertEqual(self.create(event="created")["event"], "created")

    # Technique: condition testing - 'conditions is None' is true, then false
    def test_conditions_is_none(self):
        self.assertEqual(self.create("One")["conditions"], [])
        conditions = [self.condition()]
        rule = self.create("Two", conditions=conditions)
        self.assertEqual(rule["conditions"], conditions)

    # Technique: condition testing - 'not actions' is true, then false
    def test_no_actions(self):
        self.assert_create_error("At least one action", actions=[])
        actions = [self.action()]
        self.assertEqual(self.create(actions=actions)["actions"], actions)

    # Technique: condition testing - check_condition: the field and operator
    # checks are true
    def test_field_and_operator(self):
        self.assert_condition_error("field is not valid", field="title")
        self.assert_condition_error("operator is not valid", operator=">")

    # Technique: condition testing - check_condition: 'not isinstance(value,
    # list)' is true, then 'not value' is true, then both are false
    def test_list_operator(self):
        self.assert_condition_error("needs a list", operator="in")
        self.assert_condition_error("needs a list", operator="in", value=[])
        condition = self.condition(operator="not in", value=["low"])
        self.assertEqual(BugWorkflow.check_condition(condition), condition)

    # Technique: condition testing - check_condition: the text check is true,
    # then the blank check is true
    def test_condition_value(self):
        self.assert_condition_error("value is required", value=5)
        self.assert_condition_error("value is required", value="")

    # Technique: condition testing - check_condition: 'allowed is not None' is
    # false, then true with the list check both true and false
    def test_allowed_values(self):
        free_text = self.condition("component", "==", "Anything")
        self.assertEqual(BugWorkflow.check_condition(free_text), free_text)
        self.assert_condition_error("not a valid priority", value="soon")
        self.assertEqual(BugWorkflow.check_condition(self.condition()),
                         self.condition())

    # Technique: condition testing - check_action: the type, text and blank
    # checks are true
    def test_action_checks(self):
        self.assert_action_error("Action is not valid", "delete", "a")
        self.assert_action_error("value is required", "add_tag", 5)
        self.assert_action_error("value is required", "add_tag", " ")

    # Technique: condition testing - check_action: for each action type, the
    # type is true with the value check both true and false
    def test_action_values(self):
        for action_type, good, bad, message in [
                ("set_priority", "escalate", "soon", "Priority is not valid"),
                ("notify", "watchers", "everyone", "Notify must be"),
                ("add_comment", "a" * 500, "a" * 501, "character limit")]:
            with self.subTest(action_type=action_type):
                action = self.action(action_type, good)
                self.assertEqual(BugWorkflow.check_action(action), action)
                self.assert_action_error(message, action_type, bad)


if __name__ == "__main__":
    unittest.main()
