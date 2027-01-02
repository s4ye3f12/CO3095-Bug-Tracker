import unittest

from ji239042056.test.assign_bug_base import AssignBugBase


class TestAssignBugStatements(AssignBugBase):
    """US13 - statement coverage tests for assign_bug."""

    # Technique: statement coverage - runs the "Bug not found" line
    def test_bug_not_found(self):
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.assign()

    # Technique: statement coverage - runs the "User not found" line
    def test_user_not_found(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: statement coverage - runs the "account has been deactivated"
    # line
    def test_user_deactivated(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: statement coverage - runs the "account is locked" line
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: statement coverage - runs the "Your role cannot" line
    def test_role_not_allowed(self):
        self.user.role = "developer"
        self.assert_rejected("Your role cannot")

    # Technique: statement coverage - runs the error line for a finished bug
    def test_bug_finished(self):
        self.bug.status = "Resolved"
        self.assert_rejected("when it is Resolved")

    # Technique: statement coverage - runs the "no users" line
    def test_no_users(self):
        self.users = {}
        self.assert_rejected("There are no users")

    # Technique: statement coverage - runs the "No developer is available" line
    def test_no_developers(self):
        self.users = {"jen": self.user}
        self.assert_rejected("No developer is available")

    # Technique: statement coverage - runs the error line for when everybody is
    # full
    def test_everybody_full(self):
        self.give_work("amy", 5)
        self.give_work("ben", 5)
        self.assert_rejected("maximum workload")

    # Technique: statement coverage - runs both 'continue' lines and both
    # counters in count_workload
    def test_workload_counted(self):
        self.give_work("amy", 2, "high", "Closed")
        self.give_work("ben", 1, "high")
        self.assert_assigned("amy")
        self.assertEqual(self.bug.history[0]["action"], "Assigned to amy")

    # Technique: statement coverage - runs the lines in find_candidates that
    # return the developers on the component
    def test_component_match(self):
        self.assert_assigned("ben", {"ben": ["General"]})


if __name__ == "__main__":
    unittest.main()
