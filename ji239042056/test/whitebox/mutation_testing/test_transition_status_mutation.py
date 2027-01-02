import unittest

from ji239042056.test.transition_status_base import TransitionStatusBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestTransitionStatusMutation(TransitionStatusBase):
    """US12 - mutation testing tests for transition_status."""

    # Technique: mutation testing - ROR, 'bug is None' changed to 'is not None'
    def test_bug_check(self):
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.move(None, "In Progress")

    # Technique: mutation testing - COR, a 'not' is added to or removed from
    # each user check, and ROR, 'is None' changed to 'is not None'
    def test_user_checks(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found", self.make_bug(), "In Progress")
        self.user = user
        user.active = False
        self.assert_rejected("deactivated", self.make_bug(), "In Progress")
        user.active = True
        user.locked = True
        self.assert_rejected("locked", self.make_bug(), "In Progress")
        user.locked = False
        self.assertEqual(self.move(self.make_bug(), "In Progress").status,
                         "In Progress")

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the role
    # check
    def test_role_check(self):
        self.user.role = "tester"
        self.assert_rejected("Your role cannot", self.make_bug(),
                             "In Progress")

    # Technique: mutation testing - ROR, '==' changed to '!=' and 'not in'
    # changed to 'in' for the status checks
    def test_status_checks(self):
        self.assert_rejected("Status is not valid", self.make_bug(), "Done")
        self.assert_rejected("already Open", self.make_bug(), "Open")
        self.assert_rejected("cannot move from Open to Closed",
                             self.make_bug(), "Closed")

    # Technique: mutation testing - COR, 'and' changed to 'or' in the assignee
    # check, and ROR, '==' changed to '!='
    def test_assignee_check(self):
        bug = self.make_bug()
        bug.assignee = None
        self.assert_rejected("must be assigned", bug, "In Progress")
        bug = self.make_bug("Resolved")
        bug.assignee = None
        self.assertEqual(self.move(bug, "Closed").status, "Closed")

    # Technique: mutation testing - COR, 'and' changed to 'or' in the
    # resolution check, and ROR, '==' changed to '!='
    def test_resolution_check(self):
        self.assert_rejected("Resolution is required",
                             self.make_bug("In Progress"), "Resolved", "")
        bug = self.move(self.make_bug(), "In Progress", "")
        self.assertEqual(bug.status, "In Progress")

    # Technique: mutation testing - ROR, 'new_status == "Resolved"' changed to
    # '!=' when the date is saved
    def test_resolved_date(self):
        bug = self.move(self.make_bug("In Progress"), "Resolved")
        self.assertEqual(bug.resolved_at, bug.history[0]["time"])
        self.assertEqual(bug.history[0]["resolution"],
                         "Fixed the click handler")

    # Technique: mutation testing - ROR, 'new_status == "Reopened"' changed to
    # '!=' when the date is cleared
    def test_resolved_date_cleared(self):
        bug = self.move(self.make_bug("Resolved"), "Reopened")
        self.assertIsNone(bug.resolved_at)
        bug = self.move(self.make_bug("Resolved"), "Closed")
        self.assertEqual(bug.resolved_at, "2026-01-01T10:00:00")


if __name__ == "__main__":
    unittest.main()
