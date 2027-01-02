# US13 - Assign bugs automatically, assign_bug
# White-box technique: Symbolic Execution

import unittest

from ji239042056.test.assign_bug_base import AssignBugBase


# The path tree and the meaning of the short names, such as USER_OK, are in
# assign_bug_paths.txt
class TestAssignBugSymbolic(AssignBugBase):

    # Path 1: bug is None
    def test_path_1(self):
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.assign()

    # Path 2: bug is not None AND user is None
    def test_path_2(self):
        self.user = None
        self.assert_rejected("User not found")

    # Path 3: bug is not None AND user is not None AND not user.active
    def test_path_3(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Path 4: bug is not None AND user is not None AND user.active AND
    # user.locked
    def test_path_4(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Path 5: bug is not None AND user is not None AND user.active AND not
    # user.locked AND user.role not in ASSIGN_ROLES
    def test_path_5(self):
        self.user.role = "developer"
        self.assert_rejected("Your role cannot")

    # Path 6: bug is not None AND USER_OK AND bug.status in FINISHED_STATUSES
    def test_path_6(self):
        self.bug.status = "Closed"
        self.assert_rejected("when it is Closed")

    # Path 7: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND not users
    def test_path_7(self):
        self.users = {}
        self.assert_rejected("There are no users")

    # Path 8: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND users AND developer_components is None AND not
    # candidates
    def test_path_8(self):
        self.users = {"jen": self.user}
        self.assert_rejected("No developer is available")

    # Path 9: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND users AND developer_components is None AND
    # candidates AND for username in candidates runs once AND (best[0] >=
    # MAX_WORKLOAD and bug.priority not in HIGH_PRIORITIES)
    def test_path_9(self):
        del self.users["ben"]
        self.give_work("amy", 5)
        self.assert_rejected("maximum workload")

    # Path 10: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND users AND developer_components is None AND
    # candidates AND for username in candidates runs once AND not (best[0] >=
    # MAX_WORKLOAD and bug.priority not in HIGH_PRIORITIES)
    def test_path_10(self):
        del self.users["ben"]
        self.assert_assigned("amy")
        self.assertEqual(self.bug.history[0]["action"], "Assigned to amy")

    # Path 11: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND users AND developer_components is not None AND not
    # candidates
    def test_path_11(self):
        self.users = {"jen": self.user}
        self.assert_rejected("No developer is available", {"jen": ["General"]})

    # Path 12: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND users AND developer_components is not None AND
    # candidates AND for username in candidates runs once AND (best[0] >=
    # MAX_WORKLOAD and bug.priority not in HIGH_PRIORITIES)
    def test_path_12(self):
        self.give_work("amy", 5)
        self.assert_rejected("maximum workload", {"amy": ["General"]})

    # Path 13: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND users AND developer_components is not None AND
    # candidates AND for username in candidates runs once AND not (best[0] >=
    # MAX_WORKLOAD and bug.priority not in HIGH_PRIORITIES)
    def test_path_13(self):
        self.assert_assigned("amy", {"amy": ["General"]})
        self.assertEqual(self.bug.history[0]["action"], "Assigned to amy")


if __name__ == "__main__":
    unittest.main()
