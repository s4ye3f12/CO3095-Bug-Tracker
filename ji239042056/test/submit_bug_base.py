import unittest

from source.bug_workflow import BugWorkflow
from source.models import Project, User


class SubmitBugBase(unittest.TestCase):
    """Shared set up for the US11 submit_bug tests."""

    def setUp(self):
        self.bugs = {}
        self.user = User("jen", "hash", "tester")
        self.project = Project("Website", "manager1")
        self.project.components.append("Login")

    # Every test starts with a valid bug report and only has
    # to change the one value it is testing
    def submit(self, **changes):
        values = {
            "bugs": self.bugs,
            "user": self.user,
            "project": self.project,
            "title": "Login button does nothing",
            "description": "Clicking the login button has no effect",
            "severity": "high",
            "priority": "urgent",
            "reproduction_steps": "1. Open the site 2. Click login",
            "component": "Login",
            "version": "1.2.3",
            "attachments": [{"filename": "screen.png", "size": 2000}],
        }
        values.update(changes)
        return BugWorkflow.submit_bug(**values)

    # this checks we get the right error and that no bug was saved
    def assert_rejected(self, message, **changes):
        count_before = len(self.bugs)
        with self.assertRaises(ValueError) as error:
            self.submit(**changes)
        self.assertIn(message, str(error.exception))
        self.assertEqual(len(self.bugs), count_before)
