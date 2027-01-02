import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.automation_rules_base import AutomationRulesBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestApplyAutomationRulesMutation(AutomationRulesBase):
    """US18 - mutation testing tests for apply_automation_rules."""

    def met(self, **changes):
        return BugWorkflow.conditions_met(self.bug,
                                          [self.condition(**changes)])

    def run_one(self, action_type, value):
        self.rules.clear()
        self.create(actions=[self.action(action_type, value)])
        return self.results()

    # Technique: mutation testing - ROR, 'bug is None' changed to 'is not None'
    # and the event check changed to 'in'
    def test_errors(self):
        with self.assertRaisesRegex(ValueError, "Event is not valid"):
            self.apply("deleted")
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.apply()

    # Technique: mutation testing - ROR, 'len(already_run) >= 10' changed to
    # '>' or '<', and UOI, 10 changed to 9 or 11
    def test_rule_limit(self):
        for number in range(10):
            self.create(str(number),
                        actions=[self.action("add_tag", str(number))])
        self.assertEqual(len(self.apply()), 10)
        self.assertEqual(len(self.bug.history), 10)
        self.create("10", actions=[self.action("add_tag", "10")])
        self.bug.tags.clear()
        self.assertEqual(len(self.apply()), 10)
        self.assertNotIn("10", self.bug.tags)
        self.assertEqual(self.bug.history[-1]["action"],
                         "Automation stopped at the limit of 10 rules")

    # Technique: mutation testing - AOR, 'index(old) + 1' changed to '-', '*'
    # or '/', and UOI, the position changed by 1
    def test_escalate(self):
        for old, new in [("low", "medium"), ("medium", "high"),
                         ("high", "urgent")]:
            with self.subTest(old=old):
                self.bug.priority = old
                self.run_one("set_priority", "escalate")
                self.assertEqual(self.bug.priority, new)

    # Technique: mutation testing - AOR, 'len(PRIORITIES) - 1' changed to '+',
    # '*' or '/', and ABS, the length made negative
    def test_escalate_highest(self):
        self.bug.priority = "urgent"
        self.assertEqual(self.run_one("set_priority", "escalate"), [])
        self.assertEqual(self.bug.priority, "urgent")

    # Technique: mutation testing - ROR, 'value == ESCALATE' or 'new == old'
    # changed to '!='
    def test_set_priority(self):
        self.assertEqual(self.run_one("set_priority", "urgent"),
                         ["Priority changed from low to urgent"])
        self.assertEqual(self.run_one("set_priority", "urgent"), [])

    # Technique: mutation testing - AOR, 'len(bug.comments) + 1' changed to '-'
    # or '*', and ROR, '== "Closed"' changed to '!='
    def test_comment(self):
        self.run_one("add_comment", "One")
        self.run_one("add_comment", "Two")
        self.assertEqual([comment.comment_id for comment in self.bug.comments],
                         ["BUG-1-C1", "BUG-1-C2"])
        self.bug.status = "Closed"
        self.assertEqual(self.run_one("add_comment", "Three"), [])

    # Technique: mutation testing - COR, 'or' changed to 'and' or 'not' removed
    # in the rule check, and ROR, '!=' changed to '=='
    def test_rule_used(self):
        rule = self.create()
        rule["enabled"] = False
        self.assert_nothing_applied()
        rule["enabled"] = True
        self.assert_nothing_applied("created")
        self.assertEqual(self.results(), ["Tag added: late"])

    # Technique: mutation testing - ROR, 'in already_run' changed to 'not in',
    # and 'in ACTION_EVENTS' changed to 'not in'
    def test_chained_rules(self):
        self.create("Comment", "created",
                    actions=[self.action("add_comment", "Hello")])
        self.create("Loop", "comment_added",
                    actions=[self.action("add_comment", "Again")])
        self.assertEqual(self.results("created"), ["Comment added: Hello",
                                                   "Comment added: Again"])

    # Technique: mutation testing - COR, 'and' changed to 'or' for the
    # assignee, or its 'not' removed
    def test_assignee_condition(self):
        self.assertTrue(self.met(field="assignee", value="unassigned"))
        self.assertFalse(self.met(value="unassigned"))
        self.assertTrue(self.met())
        self.bug.assignee = "dev"
        self.assertTrue(self.met(field="assignee", value="dev"))

    # Technique: mutation testing - ROR, '==' or 'in' changed to the opposite
    # in conditions_met, and COR, a 'not' removed
    def test_operators(self):
        for operator, good, bad in [("==", "low", "high"),
                                    ("!=", "high", "low"),
                                    ("in", ["low"], ["high"]),
                                    ("not in", ["high"], ["low"])]:
            with self.subTest(operator=operator):
                self.assertTrue(self.met(operator=operator, value=good))
                self.assertFalse(self.met(operator=operator, value=bad))

    # Technique: mutation testing - COR, each 'or' changed to 'and' or a 'not'
    # removed in rule_assign, and ROR, '!=' or '==' changed
    def test_assign(self):
        developer = self.users["dev"]
        self.assertEqual(self.run_one("assign_to", "nobody"), [])
        self.assertEqual(self.run_one("assign_to", "tom"), [])
        developer.active = False
        self.assertEqual(self.run_one("assign_to", "dev"), [])
        developer.active = True
        developer.locked = True
        self.assertEqual(self.run_one("assign_to", "dev"), [])
        developer.locked = False
        self.bug.status = "Closed"
        self.assertEqual(self.run_one("assign_to", "dev"), [])
        self.bug.status = "Open"
        self.assertEqual(self.run_one("assign_to", "dev"),
                         ["Assigned to dev"])
        self.assertEqual(self.run_one("assign_to", "dev"), [])

    # Technique: mutation testing - ROR, '==' changed to '!=' when tags are
    # compared
    def test_tag(self):
        self.bug.tags = ["old"]
        self.assertEqual(self.run_one("add_tag", "new"), ["Tag added: new"])
        self.assertEqual(self.run_one("add_tag", "OLD"), [])

    # Technique: mutation testing - COR, 'or' changed to 'and' or a 'not'
    # removed in rule_notify, and ROR, '== "watchers"' changed to '!='
    def test_notify(self):
        self.users["sam"].active = False
        self.users["dev"].locked = True
        self.bug.watchers = ["nobody", "sam", "dev", "jen"]
        self.create(actions=[self.action("notify", "watchers")])
        notifications = self.apply()[0]["notifications"]
        self.assertEqual([notification["recipient"]
                          for notification in notifications], ["jen"])
        self.assertEqual(self.run_one("notify", "assignee"), [])


if __name__ == "__main__":
    unittest.main()
