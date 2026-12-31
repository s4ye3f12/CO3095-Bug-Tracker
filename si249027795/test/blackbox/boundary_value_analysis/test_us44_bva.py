import unittest

from source.bug_evidence import BugEvidence
from source.models import Bug, Project, User


class TestUS44(unittest.TestCase):
    """US-44 tests using boundary value analysis."""

    def setUp(self):
        self.user = User("sam", "", "developer")
        self.project = Project("Demo", "sam")
        self.bug = Bug("BUG-1", "Login", "Details", "Demo", "alex", "low", "low")
        self.bug.reproduction_steps = "Click login"
        self.bugs = {"BUG-1": self.bug}
        self.run_story = BugEvidence.replace_attachment

    def test_byte_limits(self):
        self.bug.attachments = [{"filename": "a.txt", "size": 10}]
        limit = 5 * 1024 * 1024
        for size in (0, 1, limit - 1, limit, limit + 1):
            args = (self.bug, self.user, "a.txt", {"filename": "b.txt", "size": size}, "update")
            with self.subTest(size=size):
                if size in (0, limit + 1):
                    with self.assertRaises(ValueError):
                        self.run_story(*args)
                else:
                    self.assertEqual(self.run_story(*args)["size"], size)
