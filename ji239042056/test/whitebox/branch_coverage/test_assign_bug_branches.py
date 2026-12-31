import unittest

from source.bug_workflow import MAX_WORKLOAD, BugWorkflow
from ji239042056.test.assign_bug_base import AssignBugBase


# I made these so every if and loop in assign_bug and its helpers runs
class TestAssignBugBranches(AssignBugBase):
    """US13 - branch coverage tests for assign_bug and its helpers."""

    # Technique: branch coverage - 'bug is None' is true
    def test_bug_is_none(self):
        with self.assertRaises(ValueError) as error:
            BugWorkflow.assign_bug(None, self.user, self.users, self.bugs)
        self.assertIn("Bug not found", str(error.exception))

    # Technique: branch coverage - 'user is None' is true
    def test_user_is_none(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: branch coverage - 'not user.active' is true
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: branch coverage - 'user.locked' is true
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: branch coverage - ASSIGN_ROLES check is true
    def test_role_not_allowed(self):
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")

    # Technique: branch coverage - bug.status in FINISHED_STATUSES is true
    def test_bug_is_finished(self):
        self.bug.status = "Closed"
        self.assert_rejected("when it is Closed")

    # Technique: branch coverage - 'not users' is true
    def test_users_is_empty(self):
        self.users = {}
        self.assert_rejected("no users")

    # Technique: branch coverage - 'not candidates' is true, and both loops in
    # find_candidates finish without adding anyone
    def test_no_candidates(self):
        self.users = {"jen": self.user}
        self.assert_rejected("No developer is available")

    # Technique: branch coverage - every check is false and
    # 'developer_components is None' is true
    def test_components_not_given(self):
        self.assert_assigned("amy")

    # Technique: branch coverage - 'developer_components is None' is false,
    # component check is both true and false, 'if matching' is true
    def test_components_given(self):
        self.assert_assigned("ben", {"ben": ["General"]})

    # Technique: branch coverage - workload limit check is true
    def test_limit_reached(self):
        self.give_work("amy", MAX_WORKLOAD)
        self.give_work("ben", MAX_WORKLOAD)
        self.assert_rejected("maximum workload")

    # Technique: branch coverage - at the limit, but the priority part of the
    # workload limit check is false
    def test_limit_ignored_for_high_priority(self):
        self.bug.priority = "urgent"
        self.give_work("amy", MAX_WORKLOAD)
        self.give_work("ben", MAX_WORKLOAD)
        self.assert_assigned("amy")

    # Technique: branch coverage - every branch of the count_workload loop
    def test_count_workload_branches(self):
        self.bug.assignee = "amy"             # skipped, bug being assigned
        self.give_work("ben", 1)              # skipped, someone else's bug
        self.give_work("amy", 1, status="Resolved")     # skipped, finished
        self.give_work("amy", 1, "low")       # counted, not high priority
        self.give_work("amy", 1, "high")      # counted, high priority
        result = BugWorkflow.count_workload("amy", self.bug, self.bugs)
        self.assertEqual(result, (2, 1))


if __name__ == "__main__":
    unittest.main()
