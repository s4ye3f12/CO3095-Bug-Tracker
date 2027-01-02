# US18 - Automation rules, apply_automation_rules
# White-box technique: Symbolic Execution

import unittest

from ji239042056.test.automation_rules_base import AutomationRulesBase


# The path tree is in apply_automation_rules_paths.txt
class TestApplyAutomationRulesSymbolic(AutomationRulesBase):

    # Path 1: bug is None
    def test_path_1(self):
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.apply()

    # Path 2: bug is not None AND event not in NOTIFICATION_EVENTS
    def test_path_2(self):
        with self.assertRaisesRegex(ValueError, "Event is not valid"):
            self.apply("deleted")

    # Path 3: bug is not None AND event in NOTIFICATION_EVENTS AND events is
    # not empty at the first check AND for rule in rules runs 0 times AND
    # events is empty at the second check
    def test_path_3(self):
        self.assert_nothing_applied()

    # Path 4: bug is not None AND event in NOTIFICATION_EVENTS AND events is
    # not empty at the first check AND for rule in rules runs once AND (not
    # rule["enabled"] or rule["event"] != current) AND events is empty at the
    # second check
    def test_path_4(self):
        self.create()["enabled"] = False
        self.assert_nothing_applied()

    # Path 5: bug is not None AND event in NOTIFICATION_EVENTS AND events is
    # not empty at the first check AND for rule in rules runs once AND not (not
    # rule["enabled"] or rule["event"] != current) AND rule["name"] not in
    # already_run AND not conditions_met(bug, rule["conditions"]) AND events is
    # empty at the second check
    def test_path_5(self):
        self.create(conditions=[self.condition(value="high")])
        self.assert_nothing_applied()

    # Path 6: bug is not None AND event in NOTIFICATION_EVENTS AND events is
    # not empty at the first check AND for rule in rules runs once AND not (not
    # rule["enabled"] or rule["event"] != current) AND rule["name"] not in
    # already_run AND conditions_met(bug, rule["conditions"]) AND
    # len(already_run) < MAX_RULES_PER_EVENT AND for action in rule["actions"]
    # runs 0 times AND events is empty at the second check
    def test_path_6(self):
        self.create()["actions"] = []
        self.assert_nothing_applied()

    # Path 7: bug is not None AND event in NOTIFICATION_EVENTS AND events is
    # not empty at the first check AND for rule in rules runs once AND not (not
    # rule["enabled"] or rule["event"] != current) AND rule["name"] not in
    # already_run AND conditions_met(bug, rule["conditions"]) AND
    # len(already_run) < MAX_RULES_PER_EVENT AND for action in rule["actions"]
    # runs once AND outcome is None AND events is empty at the second check
    def test_path_7(self):
        self.bug.tags = ["late"]
        self.create()
        self.assert_nothing_applied()

    # Path 8: bug is not None AND event in NOTIFICATION_EVENTS AND events is
    # not empty at the first check AND for rule in rules runs once AND not (not
    # rule["enabled"] or rule["event"] != current) AND rule["name"] not in
    # already_run AND conditions_met(bug, rule["conditions"]) AND
    # len(already_run) < MAX_RULES_PER_EVENT AND for action in rule["actions"]
    # runs once AND outcome is not None AND action["type"] in ACTION_EVENTS AND
    # events is not empty at the second check AND second time: for rule in
    # rules runs once AND (second time: not rule["enabled"] or rule["event"] !=
    # current) AND events is empty at the third check
    def test_path_8(self):
        self.create(actions=[self.action("add_comment", "Hello")])
        self.assertEqual(self.results(), ["Comment added: Hello"])

    # Path 9: bug is not None AND event in NOTIFICATION_EVENTS AND events is
    # not empty at the first check AND for rule in rules runs once AND not (not
    # rule["enabled"] or rule["event"] != current) AND rule["name"] not in
    # already_run AND conditions_met(bug, rule["conditions"]) AND
    # len(already_run) < MAX_RULES_PER_EVENT AND for action in rule["actions"]
    # runs once AND outcome is not None AND action["type"] in ACTION_EVENTS AND
    # events is not empty at the second check AND second time: for rule in
    # rules runs once AND (second time: not (not rule["enabled"] or
    # rule["event"] != current)) AND second time: rule["name"] in already_run
    # AND events is empty at the third check
    def test_path_9(self):
        self.create(event="comment_added",
                    actions=[self.action("add_comment", "Hello")])
        self.assertEqual(self.results("comment_added"),
                         ["Comment added: Hello"])

    # Path 10: bug is not None AND event in NOTIFICATION_EVENTS AND events is
    # not empty at the first check AND for rule in rules runs once AND not (not
    # rule["enabled"] or rule["event"] != current) AND rule["name"] not in
    # already_run AND conditions_met(bug, rule["conditions"]) AND
    # len(already_run) < MAX_RULES_PER_EVENT AND for action in rule["actions"]
    # runs once AND outcome is not None AND action["type"] not in ACTION_EVENTS
    # AND events is empty at the second check
    def test_path_10(self):
        self.create()
        self.assertEqual(self.results(), ["Tag added: late"])

    # Path 11: bug is not None AND event in NOTIFICATION_EVENTS AND 11 enabled
    # rules match the event and have conditions that are met AND
    # len(already_run) >= MAX_RULES_PER_EVENT at the eleventh rule
    def test_path_11(self):
        for number in range(11):
            self.create(str(number),
                        actions=[self.action("add_tag", str(number))])
        self.assertEqual(len(self.apply()), 10)
        self.assertIn("limit of 10 rules", self.bug.history[-1]["action"])


if __name__ == "__main__":
    unittest.main()
