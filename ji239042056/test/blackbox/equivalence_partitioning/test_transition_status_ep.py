import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.transition_status_base import TransitionStatusBase


# Each kind of good and bad input is tested when a bug moves
class TestTransitionStatusEquivalence(TransitionStatusBase):
    """US12 - equivalence partitioning tests for transition_status."""

    # Technique: equivalence partitioning - valid class for every input
    def test_valid_move(self):
        bug = self.make_bug("Open")
        self.assertIs(self.move(bug, "In Progress"), bug)
        self.assertEqual(bug.status, "In Progress")

    # Technique: equivalence partitioning - valid class, checking the history
    def test_history_entry_is_added(self):
        bug = self.make_bug("In Progress")
        self.move(bug, "Resolved", "  Fixed the handler  ")
        self.assertEqual(bug.history, [{
            "action": "Status changed from In Progress to Resolved",
            "user": "jen",
            "time": bug.resolved_at,
            "resolution": "Fixed the handler"}])

    # Technique: equivalence partitioning - invalid class for bug
    def test_missing_bug(self):
        with self.assertRaises(ValueError) as error:
            self.move(None, "In Progress")
        self.assertIn("Bug not found", str(error.exception))

    # Technique: equivalence partitioning - invalid class for user
    def test_missing_user(self):
        self.user = None
        self.assert_rejected("User not found", self.make_bug(), "In Progress")

    # Technique: equivalence partitioning - invalid class for account state
    def test_deactivated_user(self):
        self.user.active = False
        self.assert_rejected("deactivated", self.make_bug(), "In Progress")

    # Technique: equivalence partitioning - invalid class for account state
    def test_locked_user(self):
        self.user.locked = True
        self.assert_rejected("locked", self.make_bug(), "In Progress")

    # Technique: equivalence partitioning - invalid class for status
    def test_unknown_status(self):
        for status in ["Finished", "in progress", "", None]:
            with self.subTest(status=status):
                self.assert_rejected("Status is not valid", self.make_bug(),
                                     status)

    # Technique: equivalence partitioning - valid and invalid classes for role
    def test_roles_for_each_status(self):
        # starting status, new status, roles that are allowed
        cases = [
            ("Open", "In Progress", ["developer", "project manager", "admin"]),
            ("In Progress", "Resolved",
             ["developer", "project manager", "admin"]),
            ("Resolved", "Closed", ["tester", "project manager", "admin"]),
            ("Resolved", "Reopened", ["tester", "project manager", "admin"]),
        ]
        # this tries every role on each move, so we see who can and can't do it
        for start, new_status, allowed in cases:
            for role in ["team member", "tester", "developer",
                         "project manager", "admin"]:
                with self.subTest(role=role, new_status=new_status):
                    self.user.role = role
                    bug = self.make_bug(start)
                    if role in allowed:
                        self.move(bug, new_status)
                        self.assertEqual(bug.status, new_status)
                    else:
                        self.assert_rejected("Your role cannot", bug,
                                             new_status)

    # Technique: equivalence partitioning - invalid class for assignee
    def test_unassigned_bug_cannot_be_started(self):
        bug = self.make_bug("Open")
        bug.assignee = None
        self.assert_rejected("must be assigned", bug, "In Progress")

    # Technique: equivalence partitioning - invalid class for resolution
    def test_missing_resolution(self):
        self.assert_rejected("Resolution is required",
                             self.make_bug("In Progress"), "Resolved", None)

    # Technique: equivalence partitioning - resolution left out when not needed
    def test_resolution_is_optional_for_other_moves(self):
        bug = self.make_bug("Resolved")
        BugWorkflow.transition_status(bug, self.user, "Closed")
        self.assertEqual(bug.status, "Closed")


if __name__ == "__main__":
    unittest.main()
