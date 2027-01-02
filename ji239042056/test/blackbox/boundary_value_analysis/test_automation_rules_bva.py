import unittest

from ji239042056.test.automation_rules_base import AutomationRulesBase

LIMIT = 10
STOPPED = "Automation stopped at the limit of 10 rules"


class TestAutomationRulesBoundaries(AutomationRulesBase):
    """US18 - boundary value analysis tests for the automation rules."""

    def create_rules(self, count, event="deadline_overdue"):
        # each rule adds its own tag, so the tags show which rules have run
        for number in range(1, count + 1):
            name = event + " " + str(number)
            self.create(name, event, actions=[self.action("add_tag", name)])

    # Technique: boundary value analysis - 0 rules and 1 rule
    def test_fewest_rules(self):
        self.assert_nothing_applied()
        self.create()
        self.assertEqual(len(self.apply()), 1)

    # Technique: boundary value analysis - one below, on and one above the
    # limit of rules for one event
    def test_rule_limit(self):
        for count, expected, stopped in [(LIMIT - 1, LIMIT - 1, False),
                                         (LIMIT, LIMIT, False),
                                         (LIMIT + 1, LIMIT, True)]:
            with self.subTest(count=count):
                self.setUp()
                self.create_rules(count)
                self.assertEqual(len(self.apply()), expected)
                self.assertEqual(len(self.bug.tags), expected)
                self.assertEqual(self.bug.history[-1]["action"] == STOPPED,
                                 stopped)

    # Technique: boundary value analysis - chained rules count towards the
    # limit, so 1 rule and 9 chained rules fit but 10 chained rules do not
    def test_rule_limit_with_chained_rules(self):
        for chained, stopped in [(LIMIT - 1, False), (LIMIT, True)]:
            with self.subTest(chained=chained):
                self.setUp()
                self.create("Escalate",
                            actions=[self.action("set_priority", "escalate")])
                self.create_rules(chained, "priority_changed")
                self.assertEqual(len(self.apply()), LIMIT)
                self.assertEqual(self.bug.history[-1]["action"] == STOPPED,
                                 stopped)

    # Technique: boundary value analysis - a rule whose conditions are false
    # does not use up the limit
    def test_unused_rules_do_not_count(self):
        self.create("Unused", conditions=[self.condition(value="urgent")])
        self.create_rules(LIMIT)
        self.assertEqual(len(self.apply()), LIMIT)
        self.assertNotEqual(self.bug.history[-1]["action"], STOPPED)

    # Technique: boundary value analysis - every step of the priority ladder,
    # it stops at urgent
    def test_priority_ladder(self):
        self.create(actions=[self.action("set_priority", "escalate")])
        for before, after in [("low", "medium"), ("medium", "high"),
                              ("high", "urgent")]:
            with self.subTest(before=before):
                self.bug.priority = before
                self.assertEqual(self.results(), ["Priority changed from "
                                                  + before + " to " + after])
                self.assertEqual(self.bug.priority, after)
        self.assert_nothing_applied()
        self.assertEqual(self.bug.priority, "urgent")

    # Technique: boundary value analysis - a rule that sets off its own event
    # runs 1 time, not 2
    def test_rule_runs_once(self):
        self.create("Loop", "priority_changed",
                    actions=[self.action("set_priority", "escalate")])
        self.assertEqual(len(self.apply("priority_changed")), 1)
        self.assertEqual(self.bug.priority, "medium")

    # Technique: boundary value analysis - a loop of 2 rules that undo each
    # other, each one runs once
    def test_loop_of_two_rules(self):
        self.create("Up", "priority_changed",
                    [self.condition(value="low")],
                    [self.action("set_priority", "high")])
        self.create("Down", "priority_changed",
                    [self.condition(value="high")],
                    [self.action("set_priority", "low")])
        self.assertEqual([entry["rule"]
                          for entry in self.apply("priority_changed")],
                         ["Up", "Down"])

    # Technique: boundary value analysis - 0 and 1 conditions, 0 and 1 actions
    def test_number_of_conditions_and_actions(self):
        self.assertEqual(self.create("None")["conditions"], [])
        self.assertEqual(self.create("Empty", conditions=[])["conditions"],
                         [])
        rule = self.create("One", conditions=[self.condition()])
        self.assertEqual(len(rule["conditions"]), 1)
        self.assertEqual(len(rule["actions"]), 1)
        self.assert_create_error("At least one action", name="No actions",
                                 actions=[])

    # Technique: boundary value analysis - comments of 1, 500 and 501
    # characters
    def test_comment_length(self):
        for length in [1, 500]:
            with self.subTest(length=length):
                rule = self.create(str(length), actions=[
                    self.action("add_comment", "a" * length)])
                self.assertEqual(len(rule["actions"][0]["value"]), length)
        self.assert_create_error("character limit", actions=[
            self.action("add_comment", "a" * 501)])

    # Technique: boundary value analysis - low, mid-range and high numbers of
    # rules inside the limits 0 to 10
    def test_rules_low_mid_range_and_high(self):
        for count in [2, 5, 8]:
            with self.subTest(count=count):
                self.setUp()
                self.create_rules(count)
                self.assertEqual(len(self.apply()), count)
                self.assertEqual(len(self.bug.tags), count)

    # Technique: boundary value analysis - low, mid-range and high comment
    # lengths inside the limits 1 to 500
    def test_comment_low_mid_range_and_high(self):
        for length in [50, 250, 450]:
            with self.subTest(length=length):
                rule = self.create(str(length), actions=[
                    self.action("add_comment", "a" * length)])
                self.assertEqual(len(rule["actions"][0]["value"]), length)


if __name__ == "__main__":
    unittest.main()
