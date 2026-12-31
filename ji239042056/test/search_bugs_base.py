import unittest

from source.bug_workflow import BugWorkflow
from source.models import Bug, Comment, User


class SearchBugsBase(unittest.TestCase):
    """Shared set up for the US15 search_bugs tests."""

    def setUp(self):
        self.user = User("jen", "hash", "developer")
        self.bugs = {}

    def add_bug(self, **changes):
        bug_id = "BUG-" + str(len(self.bugs) + 1)
        bug = Bug(bug_id, "Login button does nothing", "No effect",
                  "Website", "tom", "high", "urgent")
        bug.created_at = "2026-01-10T12:00:00"
        # this lets a test change only the values it cares about
        for name, value in changes.items():
            setattr(bug, name, value)
        self.bugs[bug_id] = bug
        return bug

    def add_comment(self, bug, text):
        bug.comments.append(Comment("C1", "tom", text))

    def search(self, **filters):
        return BugWorkflow.search_bugs(self.bugs, self.user, **filters)

    def assert_found(self, expected, **filters):
        self.assertEqual(self.search(**filters), expected)

    def assert_rejected(self, message, **filters):
        with self.assertRaises(ValueError) as error:
            self.search(**filters)
        self.assertIn(message, str(error.exception))
