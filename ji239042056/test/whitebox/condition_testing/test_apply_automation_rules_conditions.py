import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.automation_rules_base import AutomationRulesBase


class TestApplyAutomationRulesConditions(AutomationRulesBase):
    """US18 - condition testing tests for apply_automation_rules."""

    def met(self, **changes):
        return BugWorkflow.conditions_met(self.bug,
                                          [self.condition(**changes)])

    def run_action(self, action_type, value):
        outcome = BugWorkflow.run_action(
            self.bug, self.action(action_type, value), "created", self.users)
        return None if outcome is None else outcome["result"]

    # Technique: condition testing - 'bug is None' is true, then false
    def test_bug_is_none(self):
        bug = self.bug
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.apply()
        self.bug = bug
        self.assert_nothing_applied()

    # Technique: condition testing - 'event not in NOTIFICATION_EVENTS' is
    # true, then false
    def test_event_not_valid(self):
        with self.assertRaisesRegex(ValueError, "Event is not valid"):
            self.apply("deleted")
        self.assert_nothing_applied("created")

    # Technique: condition testing - 'not rule["enabled"]' is true, then the
    # event check is true, then both are false
    def test_rule_used(self):
        rule = self.create()
        rule["enabled"] = False
        self.assert_nothing_applied()
        rule["enabled"] = True
        self.assert_nothing_applied("created")
        self.assertEqual(self.results(), ["Tag added: late"])

    # Technique: condition testing - 'in already_run' is false, then true when
    # the rule sets itself off
    def test_already_run(self):
        self.create(event="comment_added",
                    actions=[self.action("add_comment", "Hello")])
        self.assertEqual(len(self.apply("comment_added")), 1)

    # Technique: condition testing - 'not conditions_met' is true, then false
    def test_conditions_not_met(self):
        self.create(conditions=[self.condition()])
        self.bug.priority = "high"
        self.assert_nothing_applied()
        self.bug.priority = "low"
        self.assertEqual(self.results(), ["Tag added: late"])

    # Technique: condition testing - the rule limit check is false for 10
    # rules, then true for 11
    def test_rule_limit(self):
        for number in range(10):
            self.create(str(number),
                        actions=[self.action("notify", "reporter")])
        self.assertEqual(len(self.apply()), 10)
        self.assertNotIn("stopped", self.bug.history[-1]["action"])
        self.create("10")
        self.assertEqual(len(self.apply()), 10)
        self.assertIn("stopped", self.bug.history[-1]["action"])

    # Technique: condition testing - 'outcome is None' is true, then false
    def test_outcome_is_none(self):
        self.create(actions=[self.action("set_priority", "low"),
                             self.action()])
        self.assertEqual(self.results(), ["Tag added: late"])

    # Technique: condition testing - 'action["type"] in ACTION_EVENTS' is
    # false, then true
    def test_action_events(self):
        self.create("Tag")
        self.create("Second", "comment_added",
                    actions=[self.action("notify", "reporter")])
        self.assertEqual(len(self.apply()), 1)
        self.create("Comment",
                    actions=[self.action("add_comment", "Hello")])
        self.assertEqual(len(self.apply()), 2)

    # Technique: condition testing - conditions_met: the assignee field check
    # is true with 'not actual' both true and false, then it is false
    def test_assignee_condition(self):
        self.assertTrue(self.met(field="assignee", value="unassigned"))
        self.bug.assignee = "dev"
        self.assertTrue(self.met(field="assignee", value="dev"))
        self.assertTrue(self.met())

    # Technique: condition testing - conditions_met: the list check and the
    # opposite check are true and false for each operator
    def test_operators(self):
        for operator, good, bad in [("==", "low", "high"),
                                    ("!=", "high", "low"),
                                    ("in", ["low"], ["high"]),
                                    ("not in", ["high"], ["low"])]:
            with self.subTest(operator=operator):
                self.assertTrue(self.met(operator=operator, value=good))
                self.assertFalse(self.met(operator=operator, value=bad))

    # Technique: condition testing - rule_priority: both conditions are true,
    # then false
    def test_rule_priority(self):
        self.assertEqual(self.run_action("set_priority", "escalate"),
                         "Priority changed from low to medium")
        self.assertIsNone(self.run_action("set_priority", "medium"))
        self.assertEqual(self.run_action("set_priority", "high"),
                         "Priority changed from medium to high")

    # Technique: condition testing - rule_assign: each condition is true in
    # turn, then all are false
    def test_rule_assign(self):
        developer = self.users["dev"]
        self.assertIsNone(self.run_action("assign_to", "nobody"))
        self.assertIsNone(self.run_action("assign_to", "tom"))
        developer.active = False
        self.assertIsNone(self.run_action("assign_to", "dev"))
        developer.active = True
        developer.locked = True
        self.assertIsNone(self.run_action("assign_to", "dev"))
        developer.locked = False
        self.bug.status = "Resolved"
        self.assertIsNone(self.run_action("assign_to", "dev"))
        self.bug.status = "Open"
        self.bug.assignee = "dev"
        self.assertIsNone(self.run_action("assign_to", "dev"))
        self.bug.assignee = None
        self.assertEqual(self.run_action("assign_to", "dev"),
                         "Assigned to dev")

    # Technique: condition testing - rule_tag: the tag comparison is false,
    # then true
    def test_rule_tag(self):
        self.bug.tags = ["old"]
        self.assertEqual(self.run_action("add_tag", "new"), "Tag added: new")
        self.assertIsNone(self.run_action("add_tag", "NEW"))

    # Technique: condition testing - rule_comment: the Closed check is true,
    # then false
    def test_rule_comment(self):
        self.bug.status = "Closed"
        self.assertIsNone(self.run_action("add_comment", "Hello"))
        self.bug.status = "Resolved"
        self.assertEqual(self.run_action("add_comment", "Hello"),
                         "Comment added: Hello")

    # Technique: condition testing - rule_notify: the watchers check is true,
    # then false
    def test_notify_target(self):
        self.bug.watchers = ["sam", "dev"]
        self.assertEqual(self.run_action("notify", "watchers"),
                         "Notifications created for watchers: 2")
        self.assertEqual(self.run_action("notify", "reporter"),
                         "Notifications created for reporter: 1")

    # Technique: condition testing - rule_notify: each condition stops the
    # notification in turn, then none do
    def test_notify_person(self):
        tester = self.users["sam"]
        self.assertIsNone(self.run_action("notify", "assignee"))
        self.bug.watchers = ["sam"]
        tester.active = False
        self.assertIsNone(self.run_action("notify", "watchers"))
        tester.active = True
        tester.locked = True
        self.assertIsNone(self.run_action("notify", "watchers"))
        tester.locked = False
        self.bug.private = True
        self.assertIsNone(self.run_action("notify", "watchers"))
        self.bug.private = False
        self.assertEqual(self.run_action("notify", "watchers"),
                         "Notifications created for watchers: 1")


if __name__ == "__main__":
    unittest.main()
