import unittest

from ji239042056.test.transition_status_base import TransitionStatusBase


class TestTransitionStatusStatements(TransitionStatusBase):
    """US12 - statement coverage tests for transition_status."""

    # Technique: statement coverage - runs the "Bug not found" line
    def test_bug_not_found(self):
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.move(None, "In Progress")

    # Technique: statement coverage - runs the "User not found" line
    def test_user_not_found(self):
        self.user = None
        self.assert_rejected("User not found", self.make_bug(), "In Progress")

    # Technique: statement coverage - runs the "account has been deactivated"
    # line
    def test_user_deactivated(self):
        self.user.active = False
        self.assert_rejected("deactivated", self.make_bug(), "In Progress")

    # Technique: statement coverage - runs the "account is locked" line
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked", self.make_bug(), "In Progress")

    # Technique: statement coverage - runs the "Your role cannot" line
    def test_role_not_allowed(self):
        self.user.role = "tester"
        self.assert_rejected("Your role cannot", self.make_bug(),
                             "In Progress")

    # Technique: statement coverage - runs the error line for each new status
    # that is not allowed
    def test_status_errors(self):
        bug = self.make_bug()
        self.assert_rejected("Status is not valid", bug, "Done")
        self.assert_rejected("already Open", bug, "Open")
        self.assert_rejected("cannot move from Open to Closed", bug, "Closed")

    # Technique: statement coverage - runs the "must be assigned" line
    def test_not_assigned(self):
        bug = self.make_bug()
        bug.assignee = None
        self.assert_rejected("must be assigned", bug, "In Progress")

    # Technique: statement coverage - runs the "Resolution is required" line
    def test_no_resolution(self):
        self.assert_rejected("Resolution is required",
                             self.make_bug("In Progress"), "Resolved", None)

    # Technique: statement coverage - runs the lines that save the resolution
    # and the resolved date
    def test_resolved(self):
        bug = self.move(self.make_bug("In Progress"), "Resolved", " Fixed ")
        self.assertEqual(bug.status, "Resolved")
        self.assertEqual(bug.history[0]["resolution"], "Fixed")
        self.assertIsNotNone(bug.resolved_at)

    # Technique: statement coverage - runs the line that clears the resolved
    # date
    def test_reopened(self):
        bug = self.move(self.make_bug("Closed"), "Reopened")
        self.assertIsNone(bug.resolved_at)


if __name__ == "__main__":
    unittest.main()
