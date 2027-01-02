import unittest

from ji239042056.test.transition_status_base import TransitionStatusBase


class TestTransitionStatusConditions(TransitionStatusBase):
    """US12 - condition testing tests for transition_status."""

    def assert_started(self):
        bug = self.move(self.make_bug(), "In Progress")
        self.assertEqual(bug.status, "In Progress")

    # Technique: condition testing - 'bug is None' is true, then false
    def test_bug_is_none(self):
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.move(None, "In Progress")
        self.assert_started()

    # Technique: condition testing - 'user is None' is true, then false
    def test_user_is_none(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found", self.make_bug(), "In Progress")
        self.user = user
        self.assert_started()

    # Technique: condition testing - 'not user.active' is true, then false
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated", self.make_bug(), "In Progress")
        self.user.active = True
        self.assert_started()

    # Technique: condition testing - 'user.locked' is true, then false
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked", self.make_bug(), "In Progress")
        self.user.locked = False
        self.assert_started()

    # Technique: condition testing - 'user.role not in
    # TRANSITION_ROLES[new_status]' is true, then false
    def test_role_not_allowed(self):
        role = self.user.role
        self.user.role = "tester"
        self.assert_rejected("Your role cannot", self.make_bug(),
                             "In Progress")
        self.user.role = role
        self.assert_started()

    # Technique: condition testing - 'new_status not in STATUSES' is true, then
    # false
    def test_status_not_in_list(self):
        self.assert_rejected("Status is not valid", self.make_bug(), "Done")
        self.assert_started()

    # Technique: condition testing - 'new_status == bug.status' is true, then
    # false
    def test_same_status(self):
        self.assert_rejected("already Open", self.make_bug(), "Open")
        self.assert_started()

    # Technique: condition testing - the ALLOWED_TRANSITIONS check is true,
    # then false
    def test_step_not_allowed(self):
        self.assert_rejected("cannot move", self.make_bug(), "Resolved")
        self.assert_started()

    # Technique: condition testing - 'new_status == "In Progress"' is true with
    # the assignee check both true and false, then it is false
    def test_assignee_needed(self):
        bug = self.make_bug()
        bug.assignee = None
        self.assert_rejected("must be assigned", bug, "In Progress")
        self.assert_started()
        bug = self.make_bug("Resolved")
        bug.assignee = None
        self.assertEqual(self.move(bug, "Closed").status, "Closed")

    # Technique: condition testing - 'new_status == "Resolved"' is true with
    # the resolution check both true and false, then it is false
    def test_resolution_needed(self):
        self.assert_rejected("Resolution is required",
                             self.make_bug("In Progress"), "Resolved", "")
        bug = self.move(self.make_bug("In Progress"), "Resolved", "Fixed")
        self.assertEqual(bug.history[0]["resolution"], "Fixed")
        bug = self.move(self.make_bug("Resolved"), "Closed", "")
        self.assertNotIn("resolution", bug.history[0])

    # Technique: condition testing - 'new_status == "Reopened"' is true, then
    # false
    def test_reopened(self):
        bug = self.move(self.make_bug("Resolved"), "Reopened")
        self.assertIsNone(bug.resolved_at)
        bug = self.move(self.make_bug("Resolved"), "Closed")
        self.assertIsNotNone(bug.resolved_at)


if __name__ == "__main__":
    unittest.main()
