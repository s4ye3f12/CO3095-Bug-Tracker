import unittest

from ji239042056.test.automation_rules_base import AutomationRulesBase


class TestCreateAutomationRuleStatements(AutomationRulesBase):
    """US18 - statement coverage tests for create_automation_rule."""

    # Technique: statement coverage - runs the "User not found" line
    def test_user_not_found(self):
        self.user = None
        self.assert_create_error("User not found")

    # Technique: statement coverage - runs the "account has been deactivated"
    # line
    def test_user_deactivated(self):
        self.user.active = False
        self.assert_create_error("deactivated")

    # Technique: statement coverage - runs the "account is locked" line
    def test_user_locked(self):
        self.user.locked = True
        self.assert_create_error("locked")

    # Technique: statement coverage - runs the "Your role cannot" line
    def test_role_not_allowed(self):
        self.user.role = "tester"
        self.assert_create_error("Your role cannot")

    # Technique: statement coverage - runs both error lines for the name
    def test_name_errors(self):
        self.assert_create_error("Rule name is required", name="")
        self.create("Rule")
        self.assert_create_error("already exists", name="rule")

    # Technique: statement coverage - runs the "Event is not valid" and "At
    # least one action" lines
    def test_event_and_action_errors(self):
        self.assert_create_error("Event is not valid", event="deleted")
        self.assert_create_error("At least one action", actions=[])

    # Technique: statement coverage - runs each error line in check_condition
    def test_condition_errors(self):
        for changes, message in [
                ({"field": "title"}, "field is not valid"),
                ({"operator": ">"}, "operator is not valid"),
                ({"operator": "in"}, "needs a list"),
                ({"value": ""}, "value is required"),
                ({"value": "soon"}, "not a valid priority")]:
            with self.subTest(message=message):
                self.assert_create_error(
                    message, conditions=[self.condition(**changes)])

    # Technique: statement coverage - runs each error line in check_action
    def test_action_errors(self):
        for action, message in [
                (("delete", "a"), "Action is not valid"),
                (("add_tag", ""), "Action value is required"),
                (("set_priority", "soon"), "Priority is not valid"),
                (("notify", "everyone"), "Notify must be"),
                (("add_comment", "a" * 501), "character limit")]:
            with self.subTest(message=message):
                self.assert_create_error(message,
                                         actions=[self.action(*action)])

    # Technique: statement coverage - runs the line that changes conditions
    # from None, and the lines that save the rule
    def test_rule_without_conditions(self):
        rule = self.create()
        self.assertEqual(rule["conditions"], [])
        self.assertEqual(self.rules, [rule])

    # Technique: statement coverage - runs both lines in check_condition that
    # set the choices, and the line that copies a list
    def test_rule_with_conditions(self):
        conditions = [self.condition(),
                      self.condition(operator="in", value=["low", "high"])]
        rule = self.create(conditions=conditions)
        self.assertEqual(rule["conditions"], conditions)


if __name__ == "__main__":
    unittest.main()
