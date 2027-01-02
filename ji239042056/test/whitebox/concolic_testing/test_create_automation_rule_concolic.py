# US18 - Automation rules, create_automation_rule
# White-box technique: Concolic Testing

import unittest

from ji239042056.test.automation_rules_base import AutomationRulesBase


# The short names, such as USER_OK, are explained in
# symbolic_execution/create_automation_rule_paths.txt
class TestCreateAutomationRuleConcolic(AutomationRulesBase):

    # Run 1: starting input, a new rule with one condition and one action when
    # another rule is saved, path constraint: USER_OK AND not is_blank(name)
    # AND for existing in rules runs once AND existing["name"].lower() !=
    # name.lower() AND event in NOTIFICATION_EVENTS AND conditions is not None
    # AND actions AND check_condition(condition) works AND check_action(action)
    # works
    def test_run_1(self):
        self.create("Another rule")
        rule = self.create(conditions=[self.condition()])
        self.assertEqual(rule["conditions"], [self.condition()])
        self.assertEqual(len(self.rules), 2)

    # Run 2: flips "check_action(action) works" from run 1, new path
    # constraint: USER_OK AND not is_blank(name) AND for existing in rules runs
    # once AND existing["name"].lower() != name.lower() AND event in
    # NOTIFICATION_EVENTS AND conditions is not None AND actions AND
    # check_condition(condition) works AND check_action(action) raises
    def test_run_2(self):
        self.create("Another rule")
        self.assert_create_error("Action value is required",
                                 conditions=[self.condition()],
                                 actions=[self.action("add_tag", " ")])

    # Run 3: flips "check_condition(condition) works" from run 1, new path
    # constraint: USER_OK AND not is_blank(name) AND for existing in rules runs
    # once AND existing["name"].lower() != name.lower() AND event in
    # NOTIFICATION_EVENTS AND conditions is not None AND actions AND
    # check_condition(condition) raises
    def test_run_3(self):
        self.create("Another rule")
        self.assert_create_error("operator is not valid",
                                 conditions=[self.condition(operator=">")])

    # Run 4: flips "actions" from run 1, new path constraint: USER_OK AND not
    # is_blank(name) AND for existing in rules runs once AND
    # existing["name"].lower() != name.lower() AND event in NOTIFICATION_EVENTS
    # AND conditions is not None AND not actions
    def test_run_4(self):
        self.create("Another rule")
        self.assert_create_error("At least one action", actions=[],
                                 conditions=[self.condition()])

    # Run 5: flips "conditions is not None" from run 1, new path constraint:
    # USER_OK AND not is_blank(name) AND for existing in rules runs once AND
    # existing["name"].lower() != name.lower() AND event in NOTIFICATION_EVENTS
    # AND conditions is None AND not actions
    def test_run_5(self):
        self.create("Another rule")
        self.assert_create_error("At least one action", actions=[])

    # Run 6: flips "event in NOTIFICATION_EVENTS" from run 1, new path
    # constraint: USER_OK AND not is_blank(name) AND for existing in rules runs
    # once AND existing["name"].lower() != name.lower() AND event not in
    # NOTIFICATION_EVENTS
    def test_run_6(self):
        self.create("Another rule")
        self.assert_create_error("Event is not valid", event="closed")

    # Run 7: flips "existing["name"].lower() != name.lower()" from run 1, new
    # path constraint: USER_OK AND not is_blank(name) AND for existing in rules
    # runs once AND existing["name"].lower() == name.lower()
    def test_run_7(self):
        self.create("Rule")
        self.assert_create_error("already exists", name="rule")

    # Run 8: flips "for existing in rules runs once" from run 1, new path
    # constraint: USER_OK AND not is_blank(name) AND for existing in rules runs
    # 0 times AND event not in NOTIFICATION_EVENTS
    def test_run_8(self):
        self.assert_create_error("Event is not valid", event="closed")

    # Run 9: flips "not is_blank(name)" from run 1, new path constraint:
    # USER_OK AND is_blank(name)
    def test_run_9(self):
        self.assert_create_error("Rule name is required", name="")

    # Run 10: flips "user.role in RULE_ROLES" from run 1, new path constraint:
    # user is not None AND user.active AND not user.locked AND user.role not in
    # RULE_ROLES
    def test_run_10(self):
        self.user.role = "developer"
        self.assert_create_error("Your role cannot")

    # Run 11: flips "not user.locked" from run 1, new path constraint: user is
    # not None AND user.active AND user.locked
    def test_run_11(self):
        self.user.locked = True
        self.assert_create_error("locked")

    # Run 12: flips "user.active" from run 1, new path constraint: user is not
    # None AND not user.active
    def test_run_12(self):
        self.user.active = False
        self.assert_create_error("deactivated")

    # Run 13: flips "user is not None" from run 1, new path constraint: user is
    # None
    def test_run_13(self):
        self.user = None
        self.assert_create_error("User not found")


if __name__ == "__main__":
    unittest.main()
