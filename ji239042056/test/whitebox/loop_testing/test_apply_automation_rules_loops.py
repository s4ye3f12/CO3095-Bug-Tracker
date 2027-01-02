import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.automation_rules_base import AutomationRulesBase


# n is 10 for the rules because of MAX_RULES_PER_EVENT. The other loops have no
# maximum, so n = 5 is used for them. The events loop always starts with one
# event, so it cannot be skipped.
class TestApplyAutomationRulesLoops(AutomationRulesBase):
    """US18 - loop testing tests for apply_automation_rules."""

    def tags(self, count):
        return ["tag" + str(number) for number in range(count)]

    def check_rules(self, count):
        for tag in self.tags(count):
            self.create(tag, actions=[self.action("add_tag", tag)])
        self.apply()
        # the eleventh rule is over the limit
        self.assertEqual(self.bug.tags, self.tags(min(count, 10)))
        self.assertEqual(len(self.bug.history), count)

    def check_events(self, count):
        # each comment adds another event, as well as the first event
        actions = [self.action("add_comment", "Hello")] * (count - 1)
        self.create(actions=actions + [self.action()])
        self.create("Second", "comment_added",
                    actions=[self.action("notify", "reporter")])
        self.assertEqual(len(self.apply()), count + (1 if count > 1 else 0))

    def check_actions(self, count):
        self.create()["actions"] = [self.action("add_tag", tag)
                                    for tag in self.tags(count)]
        self.assertEqual(self.results(), ["Tag added: " + tag
                                          for tag in self.tags(count)])

    def check_conditions(self, count):
        conditions = [self.condition()] * count
        self.assertTrue(BugWorkflow.conditions_met(self.bug, conditions))
        if count:
            conditions[-1] = self.condition(value="high")
            self.assertFalse(BugWorkflow.conditions_met(self.bug, conditions))

    def check_tags(self, count):
        self.bug.tags = self.tags(count)
        self.assertEqual(BugWorkflow.rule_tag(self.bug, "new"),
                         {"result": "Tag added: new"})
        if count:
            last = "TAG" + str(count - 1)
            self.assertIsNone(BugWorkflow.rule_tag(self.bug, last))

    def check_usernames(self, count):
        self.bug.watchers = ["tom"] * count
        self.create(actions=[self.action("notify", "watchers")])
        applied = self.apply()
        if count == 0:
            self.assertEqual(applied, [])
        else:
            self.assertEqual(len(applied[0]["notifications"]), count)

    # Technique: loop testing - rules loop, where n is MAX_RULES_PER_EVENT,
    # skipped
    def test_rules_skip(self):
        self.check_rules(0)

    # Technique: loop testing - rules loop, where n is MAX_RULES_PER_EVENT, 1
    # iteration
    def test_rules_one(self):
        self.check_rules(1)

    # Technique: loop testing - rules loop, where n is MAX_RULES_PER_EVENT, 2
    # iterations
    def test_rules_two(self):
        self.check_rules(2)

    # Technique: loop testing - rules loop, where n is MAX_RULES_PER_EVENT, n -
    # 1 = 9 iterations
    def test_rules_n_minus_1(self):
        self.check_rules(9)

    # Technique: loop testing - rules loop, where n is MAX_RULES_PER_EVENT, n =
    # 10 iterations
    def test_rules_n(self):
        self.check_rules(10)

    # Technique: loop testing - rules loop, where n is MAX_RULES_PER_EVENT, n +
    # 1 = 11 iterations
    def test_rules_n_plus_1(self):
        self.check_rules(11)

    # Technique: loop testing - events loop, 1 iteration
    def test_events_one(self):
        self.check_events(1)

    # Technique: loop testing - events loop, 2 iterations
    def test_events_two(self):
        self.check_events(2)

    # Technique: loop testing - events loop, n - 1 = 4 iterations
    def test_events_n_minus_1(self):
        self.check_events(4)

    # Technique: loop testing - events loop, n = 5 iterations
    def test_events_n(self):
        self.check_events(5)

    # Technique: loop testing - events loop, n + 1 = 6 iterations
    def test_events_n_plus_1(self):
        self.check_events(6)

    # Technique: loop testing - actions loop, skipped
    def test_actions_skip(self):
        self.check_actions(0)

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

    # Technique: loop testing - conditions loop in conditions_met, skipped
    def test_conditions_skip(self):
        self.check_conditions(0)

    # Technique: loop testing - conditions loop in conditions_met, 1 iteration
    def test_conditions_one(self):
        self.check_conditions(1)

    # Technique: loop testing - conditions loop in conditions_met, 2 iterations
    def test_conditions_two(self):
        self.check_conditions(2)

    # Technique: loop testing - conditions loop in conditions_met, n - 1 = 4
    # iterations
    def test_conditions_n_minus_1(self):
        self.check_conditions(4)

    # Technique: loop testing - conditions loop in conditions_met, n = 5
    # iterations
    def test_conditions_n(self):
        self.check_conditions(5)

    # Technique: loop testing - conditions loop in conditions_met, n + 1 = 6
    # iterations
    def test_conditions_n_plus_1(self):
        self.check_conditions(6)

    # Technique: loop testing - tags loop in rule_tag, skipped
    def test_tags_skip(self):
        self.check_tags(0)

    # Technique: loop testing - tags loop in rule_tag, 1 iteration
    def test_tags_one(self):
        self.check_tags(1)

    # Technique: loop testing - tags loop in rule_tag, 2 iterations
    def test_tags_two(self):
        self.check_tags(2)

    # Technique: loop testing - tags loop in rule_tag, n - 1 = 4 iterations
    def test_tags_n_minus_1(self):
        self.check_tags(4)

    # Technique: loop testing - tags loop in rule_tag, n = 5 iterations
    def test_tags_n(self):
        self.check_tags(5)

    # Technique: loop testing - tags loop in rule_tag, n + 1 = 6 iterations
    def test_tags_n_plus_1(self):
        self.check_tags(6)

    # Technique: loop testing - usernames loop in rule_notify, skipped
    def test_usernames_skip(self):
        self.check_usernames(0)

    # Technique: loop testing - usernames loop in rule_notify, 1 iteration
    def test_usernames_one(self):
        self.check_usernames(1)

    # Technique: loop testing - usernames loop in rule_notify, 2 iterations
    def test_usernames_two(self):
        self.check_usernames(2)

    # Technique: loop testing - usernames loop in rule_notify, n - 1 = 4
    # iterations
    def test_usernames_n_minus_1(self):
        self.check_usernames(4)

    # Technique: loop testing - usernames loop in rule_notify, n = 5 iterations
    def test_usernames_n(self):
        self.check_usernames(5)

    # Technique: loop testing - usernames loop in rule_notify, n + 1 = 6
    # iterations
    def test_usernames_n_plus_1(self):
        self.check_usernames(6)


if __name__ == "__main__":
    unittest.main()
