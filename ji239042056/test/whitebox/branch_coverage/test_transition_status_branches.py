import unittest

from ji239042056.test.transition_status_base import TransitionStatusBase


# I made these so every if in transition_status gets run
class TestTransitionStatusBranches(TransitionStatusBase):
    """US12 - branch coverage tests for transition_status."""

    # Technique: branch coverage - 'bug is None' is true
    def test_bug_is_none(self):
        with self.assertRaises(ValueError) as error:
            self.move(None, "Closed")
        self.assertIn("Bug not found", str(error.exception))

    # Technique: branch coverage - 'user is None' is true
    def test_user_is_none(self):
        self.user = None
        self.assert_rejected("User not found", self.make_bug(), "In Progress")

    # Technique: branch coverage - 'not user.active' is true
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated", self.make_bug(), "In Progress")

    # Technique: branch coverage - 'user.locked' is true
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked", self.make_bug(), "In Progress")

    # Technique: branch coverage - 'new_status not in STATUSES' is true
    def test_status_not_in_list(self):
        self.assert_rejected("Status is not valid", self.make_bug(), "bad")

    # Technique: branch coverage - 'new_status == bug.status' is true
    def test_same_status(self):
        self.assert_rejected("already Closed", self.make_bug("Closed"),
                             "Closed")

    # Technique: branch coverage - ALLOWED_TRANSITIONS check is true
    def test_transition_not_in_map(self):
        self.assert_rejected("cannot move from Open to Closed",
                             self.make_bug("Open"), "Closed")

    # Technique: branch coverage - TRANSITION_ROLES check is true
    def test_role_not_allowed(self):
        self.user.role = "guest"
        self.assert_rejected("Your role cannot", self.make_bug(),
                             "In Progress")

    # Technique: branch coverage - blank assignee check is true
    def test_no_assignee(self):
        bug = self.make_bug("Reopened")
        bug.assignee = None
        self.assert_rejected("must be assigned", bug, "In Progress")

    # Technique: branch coverage - blank resolution check is true
    def test_no_resolution(self):
        self.assert_rejected("Resolution is required",
                             self.make_bug("In Progress"), "Resolved", None)

    # Technique: branch coverage - every check is false, 'Resolved' branch runs
    def test_resolved_branch(self):
        bug = self.move(self.make_bug("In Progress"), "Resolved", "Fixed")
        self.assertEqual(bug.resolved_at, bug.history[0]["time"])
        self.assertEqual(bug.history[0]["resolution"], "Fixed")

    # Technique: branch coverage - every check is false, 'Reopened' branch runs
    def test_reopened_branch(self):
        bug = self.move(self.make_bug("Closed"), "Reopened")
        self.assertIsNone(bug.resolved_at)
        self.assertNotIn("resolution", bug.history[0])

    # Technique: branch coverage - 'Resolved' and 'Reopened' are both false
    def test_neither_branch(self):
        bug = self.move(self.make_bug("Resolved"), "Closed")
        self.assertEqual(bug.resolved_at, "2026-01-01T10:00:00")
        self.assertEqual(bug.status, "Closed")


if __name__ == "__main__":
    unittest.main()
