import unittest

from ji239042056.test.automation_rules_base import AutomationRulesBase


# The frames are numbered in the same order as the choices in
# create_automation_rule.txt
class TestCreateRuleCategoryPartition(AutomationRulesBase):
    """US18 - category partition tests for create_automation_rule."""

    def assert_created(self, conditions, action):
        rule = self.create(conditions=conditions, actions=[action])
        self.assertEqual(self.rules, [rule])
        self.assertEqual(rule, {"name": "Rule", "event": "deadline_overdue",
                                "conditions": conditions or [],
                                "actions": [action], "enabled": True})

    # Technique: category partition - frame 1 <error>, User account = not found
    def test_frame_1(self):
        self.user = None
        self.assert_create_error("User not found")

    # Technique: category partition - frame 2 <error>, User account =
    # deactivated
    def test_frame_2(self):
        self.user.active = False
        self.assert_create_error("deactivated")

    # Technique: category partition - frame 3 <error>, User account = locked
    def test_frame_3(self):
        self.user.locked = True
        self.assert_create_error("locked")

    # Technique: category partition - frame 4 <error>, User role = cannot
    # create rules
    def test_frame_4(self):
        self.user.role = "developer"
        self.assert_create_error("Your role cannot")

    # Technique: category partition - frame 5 <error>, Rule name = blank
    def test_frame_5(self):
        self.assert_create_error("Rule name is required", name=" ")

    # Technique: category partition - frame 6 <error>, Rule name = already used
    def test_frame_6(self):
        self.create("Rule")
        self.assert_create_error("already exists", name="RULE")

    # Technique: category partition - frame 7 <error>, Event = not in the list
    def test_frame_7(self):
        self.assert_create_error("Event is not valid", event="deleted")

    # Technique: category partition - frame 8 <error>, Conditions = field is
    # not valid
    def test_frame_8(self):
        self.assert_create_error("Condition field is not valid",
                                 conditions=[self.condition("title")])

    # Technique: category partition - frame 9 <error>, Conditions = operator is
    # not valid
    def test_frame_9(self):
        self.assert_create_error("Condition operator is not valid",
                                 conditions=[self.condition(operator=">")])

    # Technique: category partition - frame 10 <error>, Conditions = value is
    # blank
    def test_frame_10(self):
        self.assert_create_error("Condition value is required",
                                 conditions=[self.condition(value=" ")])

    # Technique: category partition - frame 11 <error>, Conditions = value is
    # not allowed for the field
    def test_frame_11(self):
        self.assert_create_error("not a valid priority",
                                 conditions=[self.condition(value="soon")])

    # Technique: category partition - frame 12 <error>, Conditions = list
    # operator without a list
    def test_frame_12(self):
        self.assert_create_error("needs a list of values",
                                 conditions=[self.condition(operator="in")])

    # Technique: category partition - frame 13 <error>, Actions = none
    def test_frame_13(self):
        self.assert_create_error("At least one action", actions=[])

    # Technique: category partition - frame 14 <error>, Actions = type is not
    # valid
    def test_frame_14(self):
        self.assert_create_error("Action is not valid",
                                 actions=[self.action("delete")])

    # Technique: category partition - frame 15 <error>, Actions = value is
    # blank
    def test_frame_15(self):
        self.assert_create_error("Action value is required",
                                 actions=[self.action(value=" ")])

    # Technique: category partition - frame 16 <error>, Actions = priority is
    # not valid
    def test_frame_16(self):
        self.assert_create_error("Priority is not valid",
                                 actions=[self.action("set_priority", "soon")])

    # Technique: category partition - frame 17 <error>, Actions = notify target
    # is not valid
    def test_frame_17(self):
        self.assert_create_error("Notify must be",
                                 actions=[self.action("notify", "everyone")])

    # Technique: category partition - frame 18 <error>, Actions = comment is
    # over 500 characters
    def test_frame_18(self):
        self.assert_create_error("over the character limit",
                                 actions=[self.action("add_comment",
                                                      "a" * 501)])

    # Technique: category partition - frame 19 <single>, Actions = several
    def test_frame_19(self):
        actions = [self.action("add_tag", "late"),
                   self.action("notify", "reporter")]
        self.assertEqual(self.create(actions=actions)["actions"], actions)

    # Technique: category partition - frame 20, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = none, Actions = set_priority
    def test_frame_20(self):
        self.assert_created(None, self.action("set_priority", "escalate"))

    # Technique: category partition - frame 21, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = none, Actions = assign_to
    def test_frame_21(self):
        self.assert_created(None, self.action("assign_to", "dev"))

    # Technique: category partition - frame 22, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = none, Actions = add_tag
    def test_frame_22(self):
        self.assert_created(None, self.action("add_tag", "late"))

    # Technique: category partition - frame 23, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = none, Actions = add_comment
    def test_frame_23(self):
        self.assert_created(None, self.action("add_comment", "Please check"))

    # Technique: category partition - frame 24, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = none, Actions = notify
    def test_frame_24(self):
        self.assert_created(None, self.action("notify", "watchers"))

    # Technique: category partition - frame 25, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = compares with one value, Actions = set_priority
    def test_frame_25(self):
        conditions = [self.condition("severity", "!=", "low")]
        self.assert_created(conditions,
                            self.action("set_priority", "escalate"))

    # Technique: category partition - frame 26, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = compares with one value, Actions = assign_to
    def test_frame_26(self):
        conditions = [self.condition("severity", "!=", "low")]
        self.assert_created(conditions, self.action("assign_to", "dev"))

    # Technique: category partition - frame 27, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = compares with one value, Actions = add_tag
    def test_frame_27(self):
        conditions = [self.condition("severity", "!=", "low")]
        self.assert_created(conditions, self.action("add_tag", "late"))

    # Technique: category partition - frame 28, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = compares with one value, Actions = add_comment
    def test_frame_28(self):
        conditions = [self.condition("severity", "!=", "low")]
        self.assert_created(conditions,
                            self.action("add_comment", "Please check"))

    # Technique: category partition - frame 29, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = compares with one value, Actions = notify
    def test_frame_29(self):
        conditions = [self.condition("severity", "!=", "low")]
        self.assert_created(conditions, self.action("notify", "watchers"))

    # Technique: category partition - frame 30, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = compares with a list, Actions = set_priority
    def test_frame_30(self):
        conditions = [self.condition("status", "in", ["Open"])]
        self.assert_created(conditions,
                            self.action("set_priority", "escalate"))

    # Technique: category partition - frame 31, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = compares with a list, Actions = assign_to
    def test_frame_31(self):
        conditions = [self.condition("status", "in", ["Open"])]
        self.assert_created(conditions, self.action("assign_to", "dev"))

    # Technique: category partition - frame 32, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = compares with a list, Actions = add_tag
    def test_frame_32(self):
        conditions = [self.condition("status", "in", ["Open"])]
        self.assert_created(conditions, self.action("add_tag", "late"))

    # Technique: category partition - frame 33, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = compares with a list, Actions = add_comment
    def test_frame_33(self):
        conditions = [self.condition("status", "in", ["Open"])]
        self.assert_created(conditions,
                            self.action("add_comment", "Please check"))

    # Technique: category partition - frame 34, User account = working, User
    # role = can create rules, Rule name = new, Event = in the list, Conditions
    # = compares with a list, Actions = notify
    def test_frame_34(self):
        conditions = [self.condition("status", "in", ["Open"])]
        self.assert_created(conditions, self.action("notify", "watchers"))


if __name__ == "__main__":
    unittest.main()
