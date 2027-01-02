# US18 - Automation rules, apply_automation_rules
# White-box technique: Concolic Testing

import unittest

from ji239042056.test.automation_rules_base import AutomationRulesBase


# The path tree is in symbolic_execution/apply_automation_rules_paths.txt
class TestApplyAutomationRulesConcolic(AutomationRulesBase):

    # Run 1: starting input, a rule for comment_added that adds a comment, so
    # it sets itself off, path constraint: bug is not None AND event in
    # NOTIFICATION_EVENTS AND events is not empty at the first check AND for
    # rule in rules runs once AND not (not rule["enabled"] or rule["event"] !=
    # current) AND rule["name"] not in already_run AND conditions_met(bug,
    # rule["conditions"]) AND len(already_run) < MAX_RULES_PER_EVENT AND for
    # action in rule["actions"] runs once AND outcome is not None AND
    # action["type"] in ACTION_EVENTS AND events is not empty at the second
    # check AND second time: for rule in rules runs once AND (second time: not
    # (not rule["enabled"] or rule["event"] != current)) AND second time:
    # rule["name"] in already_run AND events is empty at the third check
    def test_run_1(self):
        self.create(event="comment_added",
                    actions=[self.action("add_comment", "Please check")])
        self.assertEqual(self.results("comment_added"),
                         ["Comment added: Please check"])

    # Run 2: flips "second time: not (not rule["enabled"] or rule["event"] !=
    # current)" from run 1, new path constraint: bug is not None AND event in
    # NOTIFICATION_EVENTS AND events is not empty at the first check AND for
    # rule in rules runs once AND not (not rule["enabled"] or rule["event"] !=
    # current) AND rule["name"] not in already_run AND conditions_met(bug,
    # rule["conditions"]) AND len(already_run) < MAX_RULES_PER_EVENT AND for
    # action in rule["actions"] runs once AND outcome is not None AND
    # action["type"] in ACTION_EVENTS AND events is not empty at the second
    # check AND second time: for rule in rules runs once AND (second time: not
    # rule["enabled"] or rule["event"] != current) AND events is empty at the
    # third check
    def test_run_2(self):
        self.create(actions=[self.action("add_comment", "Please check")])
        self.assertEqual(self.results(), ["Comment added: Please check"])

    # Run 3: flips "action["type"] in ACTION_EVENTS" from run 1, new path
    # constraint: bug is not None AND event in NOTIFICATION_EVENTS AND events
    # is not empty at the first check AND for rule in rules runs once AND not
    # (not rule["enabled"] or rule["event"] != current) AND rule["name"] not in
    # already_run AND conditions_met(bug, rule["conditions"]) AND
    # len(already_run) < MAX_RULES_PER_EVENT AND for action in rule["actions"]
    # runs once AND outcome is not None AND action["type"] not in ACTION_EVENTS
    # AND events is empty at the second check
    def test_run_3(self):
        self.create()
        self.assertEqual(self.results(), ["Tag added: late"])

    # Run 4: flips "outcome is not None" from run 1, new path constraint: bug
    # is not None AND event in NOTIFICATION_EVENTS AND events is not empty at
    # the first check AND for rule in rules runs once AND not (not
    # rule["enabled"] or rule["event"] != current) AND rule["name"] not in
    # already_run AND conditions_met(bug, rule["conditions"]) AND
    # len(already_run) < MAX_RULES_PER_EVENT AND for action in rule["actions"]
    # runs once AND outcome is None AND events is empty at the second check
    def test_run_4(self):
        self.bug.tags = ["LATE"]
        self.create()
        self.assert_nothing_applied()

    # Run 5: flips "for action in rule["actions"] runs once" from run 1, new
    # path constraint: bug is not None AND event in NOTIFICATION_EVENTS AND
    # events is not empty at the first check AND for rule in rules runs once
    # AND not (not rule["enabled"] or rule["event"] != current) AND
    # rule["name"] not in already_run AND conditions_met(bug,
    # rule["conditions"]) AND len(already_run) < MAX_RULES_PER_EVENT AND for
    # action in rule["actions"] runs 0 times AND events is empty at the second
    # check
    def test_run_5(self):
        self.create()["actions"] = []
        self.assert_nothing_applied()

    # Run 6: flips "conditions_met(bug, rule["conditions"])" from run 1, new
    # path constraint: bug is not None AND event in NOTIFICATION_EVENTS AND
    # events is not empty at the first check AND for rule in rules runs once
    # AND not (not rule["enabled"] or rule["event"] != current) AND
    # rule["name"] not in already_run AND not conditions_met(bug,
    # rule["conditions"]) AND events is empty at the second check
    def test_run_6(self):
        self.create(conditions=[self.condition("status", "!=", "Open")])
        self.assert_nothing_applied()

    # Run 7: flips "for rule in rules runs once" from run 1, new path
    # constraint: bug is not None AND event in NOTIFICATION_EVENTS AND events
    # is not empty at the first check AND for rule in rules runs 0 times AND
    # events is empty at the second check
    def test_run_7(self):
        self.assert_nothing_applied()

    # Run 8: flips "event in NOTIFICATION_EVENTS" from run 1, new path
    # constraint: bug is not None AND event not in NOTIFICATION_EVENTS
    def test_run_8(self):
        with self.assertRaisesRegex(ValueError, "Event is not valid"):
            self.apply("closed")

    # Run 9: flips "bug is not None" from run 1, new path constraint: bug is
    # None
    def test_run_9(self):
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.apply()

    # Run 10: flips "len(already_run) < MAX_RULES_PER_EVENT" from run 3 by
    # adding more rules, new path constraint: bug is not None AND event in
    # NOTIFICATION_EVENTS AND 11 enabled rules match the event and have
    # conditions that are met AND len(already_run) >= MAX_RULES_PER_EVENT at
    # the eleventh rule
    def test_run_10(self):
        for number in range(12):
            self.create(str(number),
                        actions=[self.action("add_tag", str(number))])
        self.assertEqual(len(self.apply()), 10)
        self.assertIn("limit of 10 rules", self.bug.history[-1]["action"])


if __name__ == "__main__":
    unittest.main()
