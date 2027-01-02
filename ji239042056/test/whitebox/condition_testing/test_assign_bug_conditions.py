import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.assign_bug_base import AssignBugBase


class TestAssignBugConditions(AssignBugBase):
    """US13 - condition testing tests for assign_bug."""

    # Technique: condition testing - 'bug is None' is true, then false
    def test_bug_is_none(self):
        bug = self.bug
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.assign()
        self.bug = bug
        self.assert_assigned("amy")

    # Technique: condition testing - 'user is None' is true, then false
    def test_user_is_none(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found")
        self.user = user
        self.assert_assigned("amy")

    # Technique: condition testing - 'not user.active' is true, then false
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")
        self.user.active = True
        self.assert_assigned("amy")

    # Technique: condition testing - 'user.locked' is true, then false
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")
        self.user.locked = False
        self.assert_assigned("amy")

    # Technique: condition testing - 'user.role not in ASSIGN_ROLES' is true,
    # then false
    def test_role_not_allowed(self):
        role = self.user.role
        self.user.role = "developer"
        self.assert_rejected("Your role cannot")
        self.user.role = role
        self.assert_assigned("amy")

    # Technique: condition testing - 'bug.status in FINISHED_STATUSES' is true,
    # then false
    def test_bug_finished(self):
        self.bug.status = "Closed"
        self.assert_rejected("when it is Closed")
        self.bug.status = "Reopened"
        self.assert_assigned("amy")

    # Technique: condition testing - 'not users' is true, then false with 'not
    # candidates' true
    def test_users_and_candidates(self):
        self.users = {}
        self.assert_rejected("There are no users")
        self.users = {"jen": self.user}
        self.assert_rejected("No developer is available")

    # Technique: condition testing - 'developer_components is None' is true,
    # then false
    def test_components_is_none(self):
        self.assert_assigned("amy", None)
        self.assert_assigned("ben", {"ben": ["General"]})

    # Technique: condition testing - find_candidates: each part of the 'if' is
    # false in turn, then every part is true
    def test_working_developers(self):
        self.users["amy"].active = False
        self.assert_assigned("ben")
        self.users["amy"].active = True
        self.users["amy"].locked = True
        self.assert_assigned("ben")
        self.users["amy"].locked = False
        self.users["amy"].role = "tester"
        self.assert_assigned("ben")
        self.users["amy"].role = "developer"
        self.assert_assigned("amy")

    # Technique: condition testing - find_candidates: the component check is
    # false and true, so 'matching' is empty and then not empty
    def test_component_matching(self):
        users = self.users
        self.assertEqual(BugWorkflow.find_candidates(
            users, "General", {"ben": ["Login"]}), ["amy", "ben"])
        self.assertEqual(BugWorkflow.find_candidates(
            users, "Login", {"ben": ["Login"]}), ["ben"])

    # Technique: condition testing - count_workload: each condition is true and
    # then false
    def test_count_workload(self):
        self.bug.assignee = "amy"
        self.assert_workload("amy", (0, 0))
        self.give_work("ben", 1)
        self.assert_workload("amy", (0, 0))
        self.give_work("amy", 1, "high", "Resolved")
        self.assert_workload("amy", (0, 0))
        self.give_work("amy", 1, "low")
        self.assert_workload("amy", (1, 0))
        self.give_work("amy", 1, "high")
        self.assert_workload("amy", (2, 1))

    def assert_workload(self, username, expected):
        self.assertEqual(BugWorkflow.count_workload(username, self.bug,
                                                    self.bugs), expected)

    # Technique: condition testing - 'best[0] >= MAX_WORKLOAD' is false, then
    # true with the priority check both true and false
    def test_maximum_workload(self):
        del self.users["ben"]
        self.give_work("amy", 4)
        self.assert_assigned("amy")
        self.give_work("amy", 1)
        self.bug.assignee = None
        self.assert_rejected("maximum workload")
        self.bug.priority = "high"
        self.assert_assigned("amy")


if __name__ == "__main__":
    unittest.main()
