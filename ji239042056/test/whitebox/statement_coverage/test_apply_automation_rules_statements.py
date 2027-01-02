import unittest

from ji239042056.test.automation_rules_base import AutomationRulesBase


class TestApplyAutomationRulesStatements(AutomationRulesBase):
    """US18 - statement coverage tests for apply_automation_rules."""

    def run_one(self, action_type, value):
        # applies a new rule with one action and returns the results
        self.rules.clear()
        self.create(actions=[self.action(action_type, value)])
        return self.results()

    # Technique: statement coverage - runs the "Bug not found" and "Event is
    # not valid" lines
    def test_errors(self):
        with self.assertRaisesRegex(ValueError, "Event is not valid"):
            self.apply("deleted")
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.apply()

    # Technique: statement coverage - runs 'continue' for a disabled rule and
    # for conditions that are not met
    def test_rules_skipped(self):
        self.create("Disabled")["enabled"] = False
        self.create("Not met", conditions=[self.condition(value="high")])
        self.assert_nothing_applied()

    # Technique: statement coverage - runs the line that adds another event,
    # and 'continue' for a rule that has already run
    def test_rule_sets_itself_off(self):
        self.create(event="comment_added",
                    actions=[self.action("add_comment", "Hello")])
        self.assertEqual(self.results("comment_added"),
                         ["Comment added: Hello"])

    # Technique: statement coverage - runs the lines that stop at the limit
    def test_limit(self):
        for number in range(11):
            self.create(str(number),
                        actions=[self.action("add_tag", str(number))])
        self.assertEqual(len(self.apply()), 10)
        self.assertIn("limit of 10 rules", self.bug.history[-1]["action"])

    # Technique: statement coverage - runs every line in conditions_met
    def test_conditions(self):
        self.create(conditions=[
            self.condition("assignee", "==", "unassigned"),
            self.condition("priority", "in", ["low"]),
            self.condition("severity", "!=", "low")])
        self.assertEqual(self.results(), ["Tag added: late"])

    # Technique: statement coverage - runs every line in rule_priority
    def test_set_priority(self):
        self.assertEqual(self.run_one("set_priority", "escalate"),
                         ["Priority changed from low to medium"])
        self.assertEqual(self.run_one("set_priority", "medium"), [])

    # Technique: statement coverage - runs every line in rule_assign
    def test_assign_to(self):
        self.assertEqual(self.run_one("assign_to", "tom"), [])
        self.users["dev"].locked = True
        self.assertEqual(self.run_one("assign_to", "dev"), [])
        self.users["dev"].locked = False
        self.assertEqual(self.run_one("assign_to", "dev"),
                         ["Assigned to dev"])
        self.assertEqual(self.run_one("assign_to", "dev"), [])

    # Technique: statement coverage - runs every line in rule_tag
    def test_add_tag(self):
        self.assertEqual(self.run_one("add_tag", "late"), ["Tag added: late"])
        self.assertEqual(self.run_one("add_tag", "late"), [])

    # Technique: statement coverage - runs every line in rule_comment
    def test_add_comment(self):
        self.assertEqual(self.run_one("add_comment", "Hello"),
                         ["Comment added: Hello"])
        self.bug.status = "Closed"
        self.assertEqual(self.run_one("add_comment", "Hello"), [])

    # Technique: statement coverage - runs every line in rule_notify
    def test_notify(self):
        self.bug.watchers = ["sam", "nobody"]
        self.assertEqual(self.run_one("notify", "watchers"),
                         ["Notifications created for watchers: 1"])
        self.assertEqual(self.run_one("notify", "assignee"), [])


if __name__ == "__main__":
    unittest.main()
