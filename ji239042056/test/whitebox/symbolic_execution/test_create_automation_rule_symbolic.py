# US18 - Automation rules, create_automation_rule
# White-box technique: Symbolic Execution

import unittest

from ji239042056.test.automation_rules_base import AutomationRulesBase


# The path tree and the meaning of the short names, such as USER_OK, are in
# create_automation_rule_paths.txt
class TestCreateAutomationRuleSymbolic(AutomationRulesBase):

    # Path 1: user is None
    def test_path_1(self):
        self.user = None
        self.assert_create_error("User not found")

    # Path 2: user is not None AND not user.active
    def test_path_2(self):
        self.user.active = False
        self.assert_create_error("deactivated")

    # Path 3: user is not None AND user.active AND user.locked
    def test_path_3(self):
        self.user.locked = True
        self.assert_create_error("locked")

    # Path 4: user is not None AND user.active AND not user.locked AND
    # user.role not in RULE_ROLES
    def test_path_4(self):
        self.user.role = "tester"
        self.assert_create_error("Your role cannot")

    # Path 5: USER_OK AND is_blank(name)
    def test_path_5(self):
        self.assert_create_error("Rule name is required", name=" ")

    # Path 6: USER_OK AND not is_blank(name) AND for existing in rules runs 0
    # times AND event not in NOTIFICATION_EVENTS
    def test_path_6(self):
        self.assert_create_error("Event is not valid", event="deleted")

    # Path 7: USER_OK AND not is_blank(name) AND for existing in rules runs 0
    # times AND event in NOTIFICATION_EVENTS AND conditions is None AND not
    # actions
    def test_path_7(self):
        self.assert_create_error("At least one action", actions=[])

    # Path 8: USER_OK AND not is_blank(name) AND for existing in rules runs 0
    # times AND event in NOTIFICATION_EVENTS AND conditions is None AND actions
    # AND check_condition(condition) works AND check_action(action) raises
    def test_path_8(self):
        self.assert_create_error("Action is not valid",
                                 actions=[self.action("delete")])

    # Path 9: USER_OK AND not is_blank(name) AND for existing in rules runs 0
    # times AND event in NOTIFICATION_EVENTS AND conditions is None AND actions
    # AND check_condition(condition) works AND check_action(action) works
    def test_path_9(self):
        rule = self.create()
        self.assertEqual(rule["conditions"], [])
        self.assertEqual(len(self.rules), 1)

    # Path 10: USER_OK AND not is_blank(name) AND for existing in rules runs 0
    # times AND event in NOTIFICATION_EVENTS AND conditions is not None AND not
    # actions
    def test_path_10(self):
        self.assert_create_error("At least one action", actions=[],
                                 conditions=[self.condition()])

    # Path 11: USER_OK AND not is_blank(name) AND for existing in rules runs 0
    # times AND event in NOTIFICATION_EVENTS AND conditions is not None AND
    # actions AND check_condition(condition) raises
    def test_path_11(self):
        self.assert_create_error("field is not valid",
                                 conditions=[self.condition("title")])

    # Path 12: USER_OK AND not is_blank(name) AND for existing in rules runs 0
    # times AND event in NOTIFICATION_EVENTS AND conditions is not None AND
    # actions AND check_condition(condition) works AND check_action(action)
    # raises
    def test_path_12(self):
        self.assert_create_error("Action is not valid",
                                 conditions=[self.condition()],
                                 actions=[self.action("delete")])

    # Path 13: USER_OK AND not is_blank(name) AND for existing in rules runs 0
    # times AND event in NOTIFICATION_EVENTS AND conditions is not None AND
    # actions AND check_condition(condition) works AND check_action(action)
    # works
    def test_path_13(self):
        rule = self.create(conditions=[self.condition()])
        self.assertEqual(rule["conditions"], [self.condition()])
        self.assertEqual(len(self.rules), 1)

    # Path 14: USER_OK AND not is_blank(name) AND for existing in rules runs
    # once AND existing["name"].lower() == name.lower()
    def test_path_14(self):
        self.create("Rule")
        self.assert_create_error("already exists", name="RULE")

    # Path 15: USER_OK AND not is_blank(name) AND for existing in rules runs
    # once AND existing["name"].lower() != name.lower() AND event not in
    # NOTIFICATION_EVENTS
    def test_path_15(self):
        self.create("First")
        self.assert_create_error("Event is not valid", event="deleted")

    # Path 16: USER_OK AND not is_blank(name) AND for existing in rules runs
    # once AND existing["name"].lower() != name.lower() AND event in
    # NOTIFICATION_EVENTS AND conditions is None AND not actions
    def test_path_16(self):
        self.create("First")
        self.assert_create_error("At least one action", actions=[])

    # Path 17: USER_OK AND not is_blank(name) AND for existing in rules runs
    # once AND existing["name"].lower() != name.lower() AND event in
    # NOTIFICATION_EVENTS AND conditions is None AND actions AND
    # check_condition(condition) works AND check_action(action) raises
    def test_path_17(self):
        self.create("First")
        self.assert_create_error("Action is not valid",
                                 actions=[self.action("delete")])

    # Path 18: USER_OK AND not is_blank(name) AND for existing in rules runs
    # once AND existing["name"].lower() != name.lower() AND event in
    # NOTIFICATION_EVENTS AND conditions is None AND actions AND
    # check_condition(condition) works AND check_action(action) works
    def test_path_18(self):
        self.create("First")
        rule = self.create()
        self.assertEqual(rule["conditions"], [])
        self.assertEqual(len(self.rules), 2)

    # Path 19: USER_OK AND not is_blank(name) AND for existing in rules runs
    # once AND existing["name"].lower() != name.lower() AND event in
    # NOTIFICATION_EVENTS AND conditions is not None AND not actions
    def test_path_19(self):
        self.create("First")
        self.assert_create_error("At least one action", actions=[],
                                 conditions=[self.condition()])

    # Path 20: USER_OK AND not is_blank(name) AND for existing in rules runs
    # once AND existing["name"].lower() != name.lower() AND event in
    # NOTIFICATION_EVENTS AND conditions is not None AND actions AND
    # check_condition(condition) raises
    def test_path_20(self):
        self.create("First")
        self.assert_create_error("field is not valid",
                                 conditions=[self.condition("title")])

    # Path 21: USER_OK AND not is_blank(name) AND for existing in rules runs
    # once AND existing["name"].lower() != name.lower() AND event in
    # NOTIFICATION_EVENTS AND conditions is not None AND actions AND
    # check_condition(condition) works AND check_action(action) raises
    def test_path_21(self):
        self.create("First")
        self.assert_create_error("Action is not valid",
                                 conditions=[self.condition()],
                                 actions=[self.action("delete")])

    # Path 22: USER_OK AND not is_blank(name) AND for existing in rules runs
    # once AND existing["name"].lower() != name.lower() AND event in
    # NOTIFICATION_EVENTS AND conditions is not None AND actions AND
    # check_condition(condition) works AND check_action(action) works
    def test_path_22(self):
        self.create("First")
        rule = self.create(conditions=[self.condition()])
        self.assertEqual(rule["conditions"], [self.condition()])
        self.assertEqual(len(self.rules), 2)


if __name__ == "__main__":
    unittest.main()
