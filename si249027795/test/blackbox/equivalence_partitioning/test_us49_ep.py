import unittest

from source.bug_collaboration import BugCollaboration
from source.models import Bug, Project, User


class TestUS49(unittest.TestCase):
    """US-49 tests using equivalence partitioning."""

    def setUp(self):
        self.user = User("sam", "", "team member")
        self.project = Project("Demo", "sam")
        self.bug = Bug("BUG-1", "Login", "Details", "Demo", "alex", "low", "low")
        self.bug.reproduction_steps = "Click login"
        self.bugs = {"BUG-1": self.bug}
        self.run_story = BugCollaboration.manage_bug_vote

    def test_cast_duplicate_and_withdraw(self):
        args = (self.bugs, self.user, "BUG-1")
        self.assertEqual(self.run_story(*args, "cast", 3), 1)
        with self.assertRaises(ValueError):
            self.run_story(*args, "cast", 3)
        self.assertEqual(self.run_story(*args, "withdraw", 0), 0)
        self.assertEqual(self.bug.revision, 2)

    def test_closed_bug(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            self.run_story(self.bugs, self.user, "BUG-1", "cast", 1)
