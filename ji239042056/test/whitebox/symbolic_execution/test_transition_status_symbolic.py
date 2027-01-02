# US12 - Status transitions, transition_status
# White-box technique: Symbolic Execution

import unittest

from ji239042056.test.transition_status_base import TransitionStatusBase


# The path tree and the meaning of the short names, such as USER_OK, are in
# transition_status_paths.txt
class TestTransitionStatusSymbolic(TransitionStatusBase):

    # Path 1: bug is None
    def test_path_1(self):
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.move(None, "In Progress")

    # Path 2: bug is not None AND user is None
    def test_path_2(self):
        self.user = None
        self.assert_rejected("User not found", self.make_bug("Open"),
                             "In Progress")

    # Path 3: bug is not None AND user is not None AND not user.active
    def test_path_3(self):
        self.user.active = False
        self.assert_rejected("deactivated", self.make_bug("Open"),
                             "In Progress")

    # Path 4: bug is not None AND user is not None AND user.active AND
    # user.locked
    def test_path_4(self):
        self.user.locked = True
        self.assert_rejected("locked", self.make_bug("Open"), "In Progress")

    # Path 5: bug is not None AND USER_OK AND new_status not in STATUSES
    def test_path_5(self):
        self.assert_rejected("Status is not valid", self.make_bug("Open"),
                             "Finished")

    # Path 6: bug is not None AND USER_OK AND new_status in STATUSES AND
    # new_status == bug.status
    def test_path_6(self):
        self.assert_rejected("already Open", self.make_bug("Open"), "Open")

    # Path 7: bug is not None AND USER_OK AND new_status in STATUSES AND
    # new_status != bug.status AND new_status not in
    # ALLOWED_TRANSITIONS[bug.status]
    def test_path_7(self):
        self.assert_rejected("cannot move from Open to Closed",
                             self.make_bug("Open"), "Closed")

    # Path 8: bug is not None AND USER_OK AND new_status in STATUSES AND
    # new_status != bug.status AND new_status in
    # ALLOWED_TRANSITIONS[bug.status] AND user.role not in
    # TRANSITION_ROLES[new_status]
    def test_path_8(self):
        self.user.role = "tester"
        self.assert_rejected("Your role cannot", self.make_bug("Open"),
                             "In Progress")

    # Path 9: bug is not None AND USER_OK AND new_status in STATUSES AND
    # new_status != bug.status AND new_status in
    # ALLOWED_TRANSITIONS[bug.status] AND user.role in
    # TRANSITION_ROLES[new_status] AND (new_status == "In Progress" and
    # is_blank(bug.assignee))
    def test_path_9(self):
        bug = self.make_bug("Open")
        bug.assignee = None
        self.assert_rejected("must be assigned", bug, "In Progress")

    # Path 10: bug is not None AND USER_OK AND new_status in STATUSES AND
    # new_status != bug.status AND new_status in
    # ALLOWED_TRANSITIONS[bug.status] AND user.role in
    # TRANSITION_ROLES[new_status] AND not (new_status == "In Progress" and
    # is_blank(bug.assignee)) AND (new_status == "Resolved" and
    # is_blank(resolution))
    def test_path_10(self):
        self.assert_rejected("Resolution is required",
                             self.make_bug("In Progress"), "Resolved", "")

    # Path 11: bug is not None AND USER_OK AND new_status in STATUSES AND
    # new_status != bug.status AND new_status in
    # ALLOWED_TRANSITIONS[bug.status] AND user.role in
    # TRANSITION_ROLES[new_status] AND not (new_status == "In Progress" and
    # is_blank(bug.assignee)) AND not (new_status == "Resolved" and
    # is_blank(resolution)) AND new_status == "Resolved"
    def test_path_11(self):
        bug = self.move(self.make_bug("In Progress"), "Resolved")
        self.assertEqual(bug.status, "Resolved")
        self.assertEqual(bug.resolved_at, bug.history[0]["time"])
        self.assertIn("resolution", bug.history[0])

    # Path 12: bug is not None AND USER_OK AND new_status in STATUSES AND
    # new_status != bug.status AND new_status in
    # ALLOWED_TRANSITIONS[bug.status] AND user.role in
    # TRANSITION_ROLES[new_status] AND not (new_status == "In Progress" and
    # is_blank(bug.assignee)) AND not (new_status == "Resolved" and
    # is_blank(resolution)) AND new_status != "Resolved" AND new_status ==
    # "Reopened"
    def test_path_12(self):
        bug = self.move(self.make_bug("Closed"), "Reopened")
        self.assertEqual(bug.status, "Reopened")
        self.assertIsNone(bug.resolved_at)

    # Path 13: bug is not None AND USER_OK AND new_status in STATUSES AND
    # new_status != bug.status AND new_status in
    # ALLOWED_TRANSITIONS[bug.status] AND user.role in
    # TRANSITION_ROLES[new_status] AND not (new_status == "In Progress" and
    # is_blank(bug.assignee)) AND not (new_status == "Resolved" and
    # is_blank(resolution)) AND new_status != "Resolved" AND new_status !=
    # "Reopened"
    def test_path_13(self):
        bug = self.move(self.make_bug("Resolved"), "Closed")
        self.assertEqual(bug.status, "Closed")
        self.assertEqual(bug.resolved_at, "2026-01-01T10:00:00")


if __name__ == "__main__":
    unittest.main()
