import unittest

from source.bug_workflow import BugWorkflow
from source.models import Bug, User


class TransitionStatusBase(unittest.TestCase):
    """Shared set up for the US12 transition_status tests."""

    def setUp(self):
        # an admin can make every move, so tests change the role when needed
        self.user = User("jen", "hash", "admin")

    # A test can start with a bug in any status it needs
    def make_bug(self, status="Open"):
        bug = Bug("BUG-1", "Login button does nothing", "No effect",
                  "Website", "jen", "high", "urgent")
        bug.status = status
        bug.assignee = "dev1"
        if status in ["Resolved", "Closed"]:
            bug.resolved_at = "2026-01-01T10:00:00"
        return bug

    # this makes the tests shorter, it just calls transition_status for us
    def move(self, bug, new_status, resolution="Fixed the click handler"):
        return BugWorkflow.transition_status(bug, self.user, new_status,
                                             resolution)

    def assert_rejected(self, message, bug, new_status,
                        resolution="Fixed the click handler"):
        # the right error is raised and the bug is not changed
        before = (bug.status, bug.resolved_at, list(bug.history))
        with self.assertRaises(ValueError) as error:
            self.move(bug, new_status, resolution)
        self.assertIn(message, str(error.exception))
        self.assertEqual((bug.status, bug.resolved_at, bug.history), before)
