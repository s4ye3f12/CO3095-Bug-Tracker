import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.automation_rules_base import AutomationRulesBase


class TestCreateRuleBranches(AutomationRulesBase):
    """US18 - branch coverage tests for create_automation_rule and its
    helpers."""

    # Technique: branch coverage - 'user is None' is true
    def test_user_is_none(self):
        self.user = None
        self.assert_create_error("User not found")

    # Technique: branch coverage - 'not user.active' is true
    def test_user_not_active(self):
        self.user.active = False
        self.assert_create_error("deactivated")

    # Technique: branch coverage - 'user.locked' is true
    def test_user_locked(self):
        self.user.locked = True
        self.assert_create_error("locked")

    # Technique: branch coverage - RULE_ROLES check is true
    def test_role_not_allowed(self):
        self.user.role = "developer"
        self.assert_create_error("Your role cannot")

    # Technique: branch coverage - blank name check is true
    def test_name_is_blank(self):
        self.assert_create_error("Rule name is required", name=" ")

    # Technique: branch coverage - the name loop runs 0 times, then the check
    # inside it is false and then true
    def test_name_loop(self):
        self.create("One")
        self.create("Two")
        self.assertEqual(len(self.rules), 2)
        self.assert_create_error("already exists", name="two")

    # Technique: branch coverage - NOTIFICATION_EVENTS check is true
    def test_event_not_valid(self):
        self.assert_create_error("Event is not valid", event="bad")

    # Technique: branch coverage - 'conditions is None' is true, then false
    def test_conditions_is_none(self):
        self.assertEqual(self.create("One")["conditions"], [])
        rule = self.create("Two", conditions=[self.condition()])
        self.assertEqual(rule["conditions"], [self.condition()])

    # Technique: branch coverage - 'not actions' is true
    def test_no_actions(self):
        self.assert_create_error("At least one action", actions=[])

    # Technique: branch coverage - each error in check_condition
    def test_check_condition_errors(self):
        cases = [(("bad", "==", "low"), "field"),
                 (("priority", "bad", "low"), "operator"),
                 (("priority", "in", "low"), "needs a list"),
                 (("priority", "in", []), "needs a list"),
                 (("priority", "==", 1), "value is required"),
                 (("priority", "==", ""), "value is required"),
                 (("priority", "==", "bad"), "not a valid priority")]
        for condition, message in cases:
            with self.subTest(condition=condition):
                with self.assertRaisesRegex(ValueError, message):
                    BugWorkflow.check_condition(self.condition(*condition))

    # Technique: branch coverage - the list and single value branches in
    # check_condition, with and without a fixed list of allowed values
    def test_check_condition_valid(self):
        for condition in [self.condition("priority", "in", ["low", "high"]),
                          self.condition("component", "==", "General")]:
            with self.subTest(condition=condition):
                self.assertEqual(BugWorkflow.check_condition(condition),
                                 condition)

    # Technique: branch coverage - each error in check_action
    def test_check_action_errors(self):
        cases = [(("bad", "x"), "Action is not valid"),
                 (("add_tag", 1), "value is required"),
                 (("add_tag", ""), "value is required"),
                 (("set_priority", "bad"), "Priority is not valid"),
                 (("notify", "bad"), "Notify must be"),
                 (("add_comment", "a" * 501), "character limit")]
        for action, message in cases:
            with self.subTest(action=action):
                with self.assertRaisesRegex(ValueError, message):
                    BugWorkflow.check_action(self.action(*action))

    # Technique: branch coverage - every check in check_action is false
    def test_check_action_valid(self):
        self.assertEqual(BugWorkflow.check_action(
            self.action("add_tag", " late ")), self.action())


class TestApplyRulesBranches(AutomationRulesBase):
    """US18 - branch coverage tests for apply_automation_rules and its
    helpers."""

    def met(self, *conditions):
        return BugWorkflow.conditions_met(
            self.bug, [self.condition(*condition)
                       for condition in conditions])

    def run_action(self, action_type, value):
        outcome = BugWorkflow.run_action(
            self.bug, self.action(action_type, value), "created", self.users)
        return None if outcome is None else outcome["result"]

    # Technique: branch coverage - 'bug is None' is true
    def test_bug_is_none(self):
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.apply()

    # Technique: branch coverage - NOTIFICATION_EVENTS check is true
    def test_event_not_valid(self):
        with self.assertRaisesRegex(ValueError, "Event is not valid"):
            self.apply("bad")

    # Technique: branch coverage - the rules loop runs 0 times
    def test_no_rules(self):
        self.assert_nothing_applied()

    # Technique: branch coverage - each 'continue' for a rule that is skipped
    def test_rules_skipped(self):
        self.create("Disabled")["enabled"] = False
        self.create("Event", "created")
        self.create("Condition", conditions=[self.condition(value="high")])
        self.assert_nothing_applied()

    # Technique: branch coverage - 'in already_run' is true, and the
    # ACTION_EVENTS check is true
    def test_already_run(self):
        self.create("Loop", "comment_added",
                    actions=[self.action("add_comment", "Hello")])
        self.assertEqual(len(self.apply("comment_added")), 1)
        self.assertEqual(len(self.bug.comments), 1)

    # Technique: branch coverage - MAX_RULES_PER_EVENT check is true
    def test_limit_reached(self):
        for number in range(11):
            self.create(str(number),
                        actions=[self.action("add_tag", str(number))])
        self.assertEqual(len(self.apply()), 10)
        self.assertIn("Automation stopped", self.bug.history[-1]["action"])

    # Technique: branch coverage - 'outcome is None' is true then false, and
    # the ACTION_EVENTS check is false
    def test_outcome(self):
        self.bug.tags = ["late"]
        self.create(actions=[self.action(), self.action("add_tag", "new")])
        self.assertEqual(self.results(), ["Tag added: new"])

    # Technique: branch coverage - every branch in conditions_met
    def test_conditions_met(self):
        self.assertTrue(self.met())
        self.assertTrue(self.met(("assignee", "==", "unassigned")))
        self.bug.assignee = "dev"
        self.assertTrue(self.met(("assignee", "==", "dev"),
                                 ("priority", "in", ["low"])))
        self.assertTrue(self.met(("priority", "!=", "high")))
        self.assertFalse(self.met(("priority", "not in", ["low"])))

    # Technique: branch coverage - both checks in rule_priority
    def test_rule_priority(self):
        self.assertIsNone(self.run_action("set_priority", "low"))
        self.assertEqual(self.run_action("set_priority", "escalate"),
                         "Priority changed from low to medium")

    # Technique: branch coverage - each part of the checks in rule_assign
    def test_rule_assign(self):
        self.assertIsNone(self.run_action("assign_to", "nobody"))
        self.assertIsNone(self.run_action("assign_to", "sam"))
        developer = self.users["dev"]
        developer.active = False
        self.assertIsNone(self.run_action("assign_to", "dev"))
        developer.active = True
        developer.locked = True
        self.assertIsNone(self.run_action("assign_to", "dev"))
        developer.locked = False
        self.bug.status = "Closed"
        self.assertIsNone(self.run_action("assign_to", "dev"))
        self.bug.status = "Open"
        self.assertEqual(self.run_action("assign_to", "dev"),
                         "Assigned to dev")
        self.assertIsNone(self.run_action("assign_to", "dev"))

    # Technique: branch coverage - the loop in rule_tag runs 0 times, then the
    # check inside it is true and false
    def test_rule_tag(self):
        self.assertEqual(self.run_action("add_tag", "late"),
                         "Tag added: late")
        self.assertIsNone(self.run_action("add_tag", "LATE"))
        self.assertEqual(self.run_action("add_tag", "new"), "Tag added: new")

    # Technique: branch coverage - the Closed check in rule_comment
    def test_rule_comment(self):
        self.assertEqual(self.run_action("add_comment", "Hello"),
                         "Comment added: Hello")
        self.bug.status = "Closed"
        self.assertIsNone(self.run_action("add_comment", "Hello"))

    # Technique: branch coverage - every branch in rule_notify
    def test_rule_notify(self):
        self.assertIsNone(self.run_action("notify", "assignee"))
        self.assertEqual(self.run_action("notify", "reporter"),
                         "Notifications created for reporter: 1")
        self.bug.watchers = ["sam"]
        self.bug.private = True
        self.assertIsNone(self.run_action("notify", "watchers"))
        self.bug.private = False
        self.users["sam"].locked = True
        self.assertIsNone(self.run_action("notify", "watchers"))
        self.users["sam"].locked = False
        self.users["sam"].active = False
        self.assertIsNone(self.run_action("notify", "watchers"))


if __name__ == "__main__":
    unittest.main()
