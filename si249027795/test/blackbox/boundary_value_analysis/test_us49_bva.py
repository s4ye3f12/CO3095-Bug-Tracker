import unittest

from source.bug_collaboration import BugCollaboration
from source.models import Bug, Project, User


class TestUS49(unittest.TestCase):
    """US-49 tests using boundary value analysis."""

    def setUp(self):
        self.user = User("sam", "", "team member")
        self.project = Project("Demo", "sam")
        self.bug = Bug("BUG-1", "Login", "Details", "Demo", "alex", "low", "low")
        self.bug.reproduction_steps = "Click login"
        self.bugs = {"BUG-1": self.bug}
        self.run_story = BugCollaboration.manage_bug_vote

    def test_project_limit(self):
        other = Bug("B", "Title", "Body", "Demo", "sam", "low", "low")
        self.bugs["B"] = other
        other.votes.append("sam")
        for limit in (0, 1):
            with self.assertRaises(ValueError):
                self.run_story(self.bugs, self.user, "BUG-1", "cast", limit)
        self.assertEqual(self.run_story(self.bugs, self.user, "BUG-1", "cast", 2), 1)

    def test_same_user_other_project(self):
        other = Bug("B", "Title", "Body", "Other", "sam", "low", "low")
        other.votes.append("sam")
        self.bugs["B"] = other
        self.assertEqual(self.run_story(self.bugs, self.user, "BUG-1", "cast", 1), 1)
