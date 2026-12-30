import unittest

from source.bug_operations import BugOperations
from source.models import Bug, Project, User


class TestUS05(unittest.TestCase):

    def setUp(self):
        self.user = User("sam", "", "team member")
        self.project = Project("Demo", "sam")
        self.bug = Bug("BUG-1", "Login", "Details", "Demo", "alex", "low", "low")
        self.bug.reproduction_steps = "Click login"
        self.bugs = {"BUG-1": self.bug}
        self.run_story = BugOperations.bulk_edit_bugs

    def test_unchanged_is_skipped(self):
        self.assertEqual(self.run_story(self.bugs, self.user, ["BUG-1"], {"priority": "low"}), [])
        self.assertEqual(self.bug.history, [])

    def test_private_branch(self):
        self.bug.private = True
        with self.assertRaises(ValueError):
            self.run_story(self.bugs, self.user, ["BUG-1"], {"priority": "high"})
