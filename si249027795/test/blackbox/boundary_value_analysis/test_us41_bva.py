import unittest

from source.bug_operations import BugOperations
from source.models import Bug, Project, User


class TestUS41(unittest.TestCase):
    """US-41 tests using boundary value analysis."""

    def setUp(self):
        self.user = User("sam", "", "tester")
        self.project = Project("Demo", "sam")
        self.bug = Bug("BUG-1", "Login", "Details", "Demo", "alex", "low", "low")
        self.bug.reproduction_steps = "Click login"
        self.bugs = {"BUG-1": self.bug}
        self.run_story = BugOperations.clone_bug

    def test_title_limit(self):
        fields = ["description", "reproduction_steps"]
        for size in (99, 100, 101):
            with self.subTest(size=size):
                args = (self.bugs, self.user, "BUG-1", self.project, "a" * size, fields)
                if size == 101:
                    with self.assertRaises(ValueError):
                        self.run_story(*args)
                else:
                    self.assertEqual(len(self.run_story(*args).title), size)
