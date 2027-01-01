import copy
import unittest

from source.bug_workflow import BugWorkflow
from source.models import Bug, User


class NotificationsBase(unittest.TestCase):
    """Shared set up for the US17 manage_notifications tests."""

    def setUp(self):
        # I cause the events and sam is the only watcher
        self.user = User("jen", "hash", "developer")
        self.watcher = User("sam", "hash", "tester")
        self.users = {"jen": self.user, "sam": self.watcher}
        self.bug = Bug("BUG-1", "Login fails", "No effect", "Website", "tom",
                       "medium", "low")
        self.bug.watchers = ["sam"]
        self.preferences = {}

    def notify(self, event="comment_added"):
        return BugWorkflow.manage_notifications(
            self.bug, self.user, event, self.preferences, self.users)

    def recipients(self, event="comment_added"):
        return [notification["recipient"]
                for notification in self.notify(event)]

    def assert_rejected(self, message, event="comment_added"):
        # the right error is raised and the bug is not changed
        before = copy.deepcopy(vars(self.bug)) if self.bug else None
        with self.assertRaises(ValueError) as error:
            self.notify(event)
        self.assertIn(message, str(error.exception))
        if self.bug:
            self.assertEqual(vars(self.bug), before)
