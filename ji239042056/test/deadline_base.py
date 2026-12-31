import unittest
from unittest.mock import patch

from source.bug_workflow import BugWorkflow
from source.models import Bug, User

CREATED = "2026-01-01T09:00:00"
NOW = "2026-01-02T09:00:00"


class DeadlineBase(unittest.TestCase):
    """Shared set up for the US14 deadline tests."""

    def setUp(self):
        # this fixes the current time so the results never depend on today
        clock = patch("source.bug_workflow.now_text", return_value=NOW)
        clock.start()
        self.addCleanup(clock.stop)
        self.user = User("jen", "hash", "project manager")
        self.bug = self.make_bug()

    def make_bug(self, priority="medium", status="Open"):
        bug = Bug("BUG-1", "Login button does nothing", "No effect",
                  "Website", "jen", "high", priority)
        bug.created_at = CREATED
        bug.status = status
        return bug

    def set_deadline(self, deadline, reason="Customer asked for it"):
        return BugWorkflow.set_deadline(self.bug, self.user, deadline, reason)

    def status_at(self, now, warning_ratio=0.5):
        return BugWorkflow.check_deadline_status(self.bug, now, warning_ratio)

    def assert_error(self, message, function, *values):
        with self.assertRaises(ValueError) as error:
            function(*values)
        self.assertIn(message, str(error.exception))

    def assert_rejected(self, message, deadline="2026-01-20",
                        reason="Customer asked for it"):
        # the right error is raised and the bug is not changed
        self.assert_error(message, self.set_deadline, deadline, reason)
        self.assertFalse(hasattr(self.bug, "deadline"))
        self.assertEqual(self.bug.history, [])
