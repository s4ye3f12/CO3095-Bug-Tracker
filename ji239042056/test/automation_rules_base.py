import copy
import unittest

from source.bug_workflow import BugWorkflow
from source.models import Bug, User


class AutomationRulesBase(unittest.TestCase):
    """Shared set up for the US18 automation rule tests."""

    def setUp(self):
        self.user = User("jen", "hash", "project manager")
        self.users = {"jen": self.user,
                      "dev": User("dev", "hash", "developer"),
                      "tom": User("tom", "hash", "tester"),
                      "sam": User("sam", "hash", "tester")}
        self.bug = Bug("BUG-1", "Login fails", "No effect", "Website", "tom",
                       "high", "low")
        self.rules = []

    def condition(self, field="priority", operator="==", value="low"):
        return {"field": field, "operator": operator, "value": value}

    def action(self, action_type="add_tag", value="late"):
        return {"type": action_type, "value": value}

    def create(self, name="Rule", event="deadline_overdue", conditions=None,
               actions=None):
        # adds one tag unless other actions are given
        if actions is None:
            actions = [self.action()]
        return BugWorkflow.create_automation_rule(
            self.user, self.rules, name, event, conditions, actions)

    def apply(self, event="deadline_overdue"):
        return BugWorkflow.apply_automation_rules(self.bug, self.rules, event,
                                                  self.users)

    def results(self, event="deadline_overdue"):
        return [entry["result"] for entry in self.apply(event)]

    def assert_create_error(self, message, **changes):
        # the right error is raised and no rule is saved
        before = copy.deepcopy(self.rules)
        with self.assertRaises(ValueError) as error:
            self.create(**changes)
        self.assertIn(message, str(error.exception))
        self.assertEqual(self.rules, before)

    def assert_nothing_applied(self, event="deadline_overdue"):
        before = copy.deepcopy(vars(self.bug))
        self.assertEqual(self.apply(event), [])
        self.assertEqual(vars(self.bug), before)
