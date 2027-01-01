import unittest

from source.bug_workflow import BugWorkflow
from source.models import Bug, User


class AssignBugBase(unittest.TestCase):
    """Shared set up for the US13 assign_bug tests."""

    def setUp(self):
        # this gives every test a manager, two free developers and one bug
        self.user = User("jen", "hash", "project manager")
        self.users = {"jen": self.user}
        self.bugs = {}
        self.add_user("amy")
        self.add_user("ben")
        self.bug = self.add_bug()

    def add_user(self, username, role="developer"):
        self.users[username] = User(username, "hash", role)
        return self.users[username]

    def add_bug(self, assignee=None, priority="low", status="Open"):
        bug_id = "BUG-" + str(len(self.bugs) + 1)
        bug = Bug(bug_id, "Bug " + bug_id, "No effect", "Website", "jen",
                  "high", priority)
        bug.assignee = assignee
        bug.status = status
        self.bugs[bug_id] = bug
        return bug

    # I made this so we can make a developer busy by giving them bugs
    def give_work(self, username, amount, priority="low", status="Open"):
        for _ in range(amount):
            self.add_bug(username, priority, status)

    def assign(self, developer_components=None):
        return BugWorkflow.assign_bug(self.bug, self.user, self.users,
                                      self.bugs, developer_components)

    def assert_assigned(self, username, developer_components=None):
        self.assertIs(self.assign(developer_components), self.bug)
        self.assertEqual(self.bug.assignee, username)

    # this checks we get the right error and that the bug didn't change
    def assert_rejected(self, message, developer_components=None):
        before = (self.bug.assignee, list(self.bug.history))
        with self.assertRaises(ValueError) as error:
            self.assign(developer_components)
        self.assertIn(message, str(error.exception))
        self.assertEqual((self.bug.assignee, self.bug.history), before)
