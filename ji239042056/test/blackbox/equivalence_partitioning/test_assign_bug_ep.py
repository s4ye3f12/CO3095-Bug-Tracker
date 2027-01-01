import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.assign_bug_base import AssignBugBase


# I made these so each group of similar inputs gets tested, because if one
# value in a group works then the rest should too
class TestAssignBugEquivalence(AssignBugBase):
    """US13 - equivalence partitioning tests for assign_bug."""

    # Technique: equivalence partitioning - valid class, checking the history
    def test_history_entry_is_added(self):
        self.assert_assigned("amy")
        self.assertEqual(len(self.bug.history), 1)
        entry = self.bug.history[0]
        self.assertEqual(entry["action"], "Assigned to amy")
        self.assertEqual(entry["user"], "jen")
        self.assertIn("time", entry)

    # Technique: equivalence partitioning - invalid class for bug
    def test_missing_bug(self):
        with self.assertRaises(ValueError) as error:
            BugWorkflow.assign_bug(None, self.user, self.users, self.bugs)
        self.assertIn("Bug not found", str(error.exception))

    # Technique: equivalence partitioning - invalid class for user
    def test_missing_user(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: equivalence partitioning - invalid class for account state
    def test_deactivated_user(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: equivalence partitioning - invalid class for account state
    def test_locked_user(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: equivalence partitioning - valid classes for role
    def test_roles_that_can_assign(self):
        for role in ["project manager", "admin"]:
            with self.subTest(role=role):
                self.user.role = role
                self.assert_assigned("amy")

    # Technique: equivalence partitioning - invalid classes for role
    def test_roles_that_cannot_assign(self):
        for role in ["team member", "tester", "developer"]:
            with self.subTest(role=role):
                self.user.role = role
                self.assert_rejected("Your role cannot assign bugs")

    # Technique: equivalence partitioning - valid classes for bug status
    def test_statuses_that_can_be_assigned(self):
        for status in ["Open", "In Progress", "Reopened"]:
            with self.subTest(status=status):
                self.bug.status = status
                self.assert_assigned("amy")
                self.assertEqual(self.bug.status, status)

    # Technique: equivalence partitioning - invalid classes for bug status
    def test_statuses_that_cannot_be_assigned(self):
        for status in ["Resolved", "Closed"]:
            with self.subTest(status=status):
                self.bug.status = status
                self.assert_rejected("when it is " + status)

    # Technique: equivalence partitioning - invalid classes for users
    def test_no_users(self):
        for users in [{}, None]:
            with self.subTest(users=users):
                self.users = users
                self.assert_rejected("no users")

    # Technique: equivalence partitioning - invalid classes for developer
    def test_unsuitable_developers_are_skipped(self):
        changes = [("active", False), ("locked", True), ("role", "tester")]
        for name, value in changes:
            with self.subTest(name=name):
                self.setUp()
                setattr(self.users["amy"], name, value)
                self.assert_assigned("ben")

    # Technique: equivalence partitioning - invalid class, nobody is suitable
    def test_nobody_is_eligible(self):
        self.users["amy"].active = False
        self.users["ben"].locked = True
        self.assert_rejected("No developer is available")

    # Technique: equivalence partitioning - component handled by a developer
    def test_component_match_is_preferred(self):
        # ben is busier than amy but is the one who handles the component
        self.give_work("ben", 2)
        self.assert_assigned("ben", {"amy": ["Login"], "ben": ["General"]})

    # Technique: equivalence partitioning - component handled by nobody
    def test_component_without_a_match(self):
        self.give_work("amy", 1)
        self.assert_assigned("ben", {"amy": ["Login"], "ben": ["Search"]})

    # Technique: equivalence partitioning - component match is not eligible
    def test_component_match_is_locked(self):
        self.users["ben"].locked = True
        self.assert_assigned("amy", {"ben": ["General"]})

    # Technique: equivalence partitioning - finished bugs are not workload
    def test_finished_bugs_are_not_counted(self):
        self.give_work("amy", 3, status="Resolved")
        self.give_work("amy", 3, status="Closed")
        self.give_work("ben", 1)
        self.assert_assigned("amy")

    # Technique: equivalence partitioning - all unfinished bugs are workload
    def test_unfinished_bugs_are_counted(self):
        for status in ["Open", "In Progress", "Reopened"]:
            with self.subTest(status=status):
                self.setUp()
                self.give_work("amy", 1, status=status)
                self.assert_assigned("ben")

    # Technique: equivalence partitioning - bug that already has an assignee
    def test_bug_being_assigned_is_not_counted(self):
        self.bug.assignee = "amy"
        self.assert_assigned("amy")

    # Technique: equivalence partitioning - tie broken by high priority bugs
    def test_tie_on_workload(self):
        for priority in ["high", "urgent"]:
            with self.subTest(priority=priority):
                self.setUp()
                self.give_work("amy", 1, priority)
                self.give_work("ben", 1, "medium")
                self.assert_assigned("ben")

    # Technique: equivalence partitioning - full tie broken by username
    def test_tie_on_everything(self):
        # added last and with a capital letter, but still first from A to Z
        self.add_user("Zoe")
        self.add_user("Abe")
        self.assert_assigned("Abe")


if __name__ == "__main__":
    unittest.main()
