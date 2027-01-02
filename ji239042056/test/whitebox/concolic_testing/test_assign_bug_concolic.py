# US13 - Assign bugs automatically, assign_bug
# White-box technique: Concolic Testing

import unittest

from ji239042056.test.assign_bug_base import AssignBugBase


# The short names, such as USER_OK, are explained in
# symbolic_execution/assign_bug_paths.txt
class TestAssignBugConcolic(AssignBugBase):

    # Run 1: starting input, ben is the only developer on the component and has
    # no work, path constraint: bug is not None AND USER_OK AND bug.status not
    # in FINISHED_STATUSES AND users AND developer_components is not None AND
    # candidates AND for username in candidates runs once AND not (best[0] >=
    # MAX_WORKLOAD and bug.priority not in HIGH_PRIORITIES)
    def test_run_1(self):
        self.assert_assigned("ben", {"ben": ["General"]})
        self.assertEqual(self.bug.history[0]["action"], "Assigned to ben")

    # Run 2: flips "not (best[0] >= MAX_WORKLOAD and bug.priority not in
    # HIGH_PRIORITIES)" from run 1, new path constraint: bug is not None AND
    # USER_OK AND bug.status not in FINISHED_STATUSES AND users AND
    # developer_components is not None AND candidates AND for username in
    # candidates runs once AND (best[0] >= MAX_WORKLOAD and bug.priority not in
    # HIGH_PRIORITIES)
    def test_run_2(self):
        self.give_work("ben", 7)
        self.assert_rejected("maximum workload", {"ben": ["General"]})

    # Run 3: flips "candidates" from run 1, new path constraint: bug is not
    # None AND USER_OK AND bug.status not in FINISHED_STATUSES AND users AND
    # developer_components is not None AND not candidates
    def test_run_3(self):
        self.users = {"jen": self.user}
        self.assert_rejected("No developer is available", {"jen": ["General"]})

    # Run 4: flips "developer_components is not None" from run 1, new path
    # constraint: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND users AND developer_components is None AND not
    # candidates
    def test_run_4(self):
        self.users = {"jen": self.user}
        self.assert_rejected("No developer is available")

    # Run 5: flips "users" from run 1, new path constraint: bug is not None AND
    # USER_OK AND bug.status not in FINISHED_STATUSES AND not users
    def test_run_5(self):
        self.users = {}
        self.assert_rejected("There are no users")

    # Run 6: flips "bug.status not in FINISHED_STATUSES" from run 1, new path
    # constraint: bug is not None AND USER_OK AND bug.status in
    # FINISHED_STATUSES
    def test_run_6(self):
        self.bug.status = "Resolved"
        self.assert_rejected("when it is Resolved")

    # Run 7: flips "user.role in ASSIGN_ROLES" from run 1, new path constraint:
    # bug is not None AND user is not None AND user.active AND not user.locked
    # AND user.role not in ASSIGN_ROLES
    def test_run_7(self):
        self.user.role = "tester"
        self.assert_rejected("Your role cannot")

    # Run 8: flips "not user.locked" from run 1, new path constraint: bug is
    # not None AND user is not None AND user.active AND user.locked
    def test_run_8(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Run 9: flips "user.active" from run 1, new path constraint: bug is not
    # None AND user is not None AND not user.active
    def test_run_9(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Run 10: flips "user is not None" from run 1, new path constraint: bug is
    # not None AND user is None
    def test_run_10(self):
        self.user = None
        self.assert_rejected("User not found")

    # Run 11: flips "bug is not None" from run 1, new path constraint: bug is
    # None
    def test_run_11(self):
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.assign()


if __name__ == "__main__":
    unittest.main()
