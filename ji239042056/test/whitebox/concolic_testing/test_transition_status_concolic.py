# US12 - Status transitions, transition_status
# White-box technique: Concolic Testing

import unittest

from ji239042056.test.transition_status_base import TransitionStatusBase


# The short names, such as USER_OK, are explained in
# symbolic_execution/transition_status_paths.txt
class TestTransitionStatusConcolic(TransitionStatusBase):

    # Run 1: starting input, an admin moves a bug from In Progress to Resolved,
    # path constraint: bug is not None AND USER_OK AND new_status in STATUSES
    # AND new_status != bug.status AND new_status in
    # ALLOWED_TRANSITIONS[bug.status] AND user.role in
    # TRANSITION_ROLES[new_status] AND not (new_status == "In Progress" and
    # is_blank(bug.assignee)) AND not (new_status == "Resolved" and
    # is_blank(resolution)) AND new_status == "Resolved"
    def test_run_1(self):
        bug = self.move(self.make_bug("In Progress"), "Resolved")
        self.assertEqual(bug.status, "Resolved")
        self.assertEqual(bug.resolved_at, bug.history[0]["time"])
        self.assertIn("resolution", bug.history[0])

    # Run 2: flips "new_status == "Resolved"" from run 1, new path constraint:
    # bug is not None AND USER_OK AND new_status in STATUSES AND new_status !=
    # bug.status AND new_status in ALLOWED_TRANSITIONS[bug.status] AND
    # user.role in TRANSITION_ROLES[new_status] AND not (new_status == "In
    # Progress" and is_blank(bug.assignee)) AND not (new_status == "Resolved"
    # and is_blank(resolution)) AND new_status != "Resolved" AND new_status ==
    # "Reopened"
    def test_run_2(self):
        bug = self.move(self.make_bug("Resolved"), "Reopened")
        self.assertEqual(bug.status, "Reopened")
        self.assertIsNone(bug.resolved_at)

    # Run 3: flips "new_status == "Reopened"" from run 2, new path constraint:
    # bug is not None AND USER_OK AND new_status in STATUSES AND new_status !=
    # bug.status AND new_status in ALLOWED_TRANSITIONS[bug.status] AND
    # user.role in TRANSITION_ROLES[new_status] AND not (new_status == "In
    # Progress" and is_blank(bug.assignee)) AND not (new_status == "Resolved"
    # and is_blank(resolution)) AND new_status != "Resolved" AND new_status !=
    # "Reopened"
    def test_run_3(self):
        bug = self.move(self.make_bug("Resolved"), "Closed")
        self.assertEqual(bug.status, "Closed")
        self.assertEqual(bug.resolved_at, "2026-01-01T10:00:00")

    # Run 4: flips "not (new_status == "Resolved" and is_blank(resolution))"
    # from run 1, new path constraint: bug is not None AND USER_OK AND
    # new_status in STATUSES AND new_status != bug.status AND new_status in
    # ALLOWED_TRANSITIONS[bug.status] AND user.role in
    # TRANSITION_ROLES[new_status] AND not (new_status == "In Progress" and
    # is_blank(bug.assignee)) AND (new_status == "Resolved" and
    # is_blank(resolution))
    def test_run_4(self):
        self.assert_rejected("Resolution is required",
                             self.make_bug("In Progress"), "Resolved", None)

    # Run 5: flips "not (new_status == "In Progress" and
    # is_blank(bug.assignee))" from run 1, new path constraint: bug is not None
    # AND USER_OK AND new_status in STATUSES AND new_status != bug.status AND
    # new_status in ALLOWED_TRANSITIONS[bug.status] AND user.role in
    # TRANSITION_ROLES[new_status] AND (new_status == "In Progress" and
    # is_blank(bug.assignee))
    def test_run_5(self):
        bug = self.make_bug("Open")
        bug.assignee = " "
        self.assert_rejected("must be assigned", bug, "In Progress")

    # Run 6: flips "user.role in TRANSITION_ROLES[new_status]" from run 1, new
    # path constraint: bug is not None AND USER_OK AND new_status in STATUSES
    # AND new_status != bug.status AND new_status in
    # ALLOWED_TRANSITIONS[bug.status] AND user.role not in
    # TRANSITION_ROLES[new_status]
    def test_run_6(self):
        self.user.role = "team member"
        self.assert_rejected("Your role cannot", self.make_bug("Open"),
                             "In Progress")

    # Run 7: flips "new_status in ALLOWED_TRANSITIONS[bug.status]" from run 1,
    # new path constraint: bug is not None AND USER_OK AND new_status in
    # STATUSES AND new_status != bug.status AND new_status not in
    # ALLOWED_TRANSITIONS[bug.status]
    def test_run_7(self):
        self.assert_rejected("cannot move from Closed to Resolved",
                             self.make_bug("Closed"), "Resolved")

    # Run 8: flips "new_status != bug.status" from run 1, new path constraint:
    # bug is not None AND USER_OK AND new_status in STATUSES AND new_status ==
    # bug.status
    def test_run_8(self):
        self.assert_rejected("already Open", self.make_bug("Open"), "Open")

    # Run 9: flips "new_status in STATUSES" from run 1, new path constraint:
    # bug is not None AND USER_OK AND new_status not in STATUSES
    def test_run_9(self):
        self.assert_rejected("Status is not valid", self.make_bug("Open"),
                             "Done")

    # Run 10: flips "not user.locked" from run 1, new path constraint: bug is
    # not None AND user is not None AND user.active AND user.locked
    def test_run_10(self):
        self.user.locked = True
        self.assert_rejected("locked", self.make_bug("Open"), "In Progress")

    # Run 11: flips "user.active" from run 1, new path constraint: bug is not
    # None AND user is not None AND not user.active
    def test_run_11(self):
        self.user.active = False
        self.assert_rejected("deactivated", self.make_bug("Open"),
                             "In Progress")

    # Run 12: flips "user is not None" from run 1, new path constraint: bug is
    # not None AND user is None
    def test_run_12(self):
        self.user = None
        self.assert_rejected("User not found", self.make_bug("Open"),
                             "In Progress")

    # Run 13: flips "bug is not None" from run 1, new path constraint: bug is
    # None
    def test_run_13(self):
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.move(None, "In Progress")


if __name__ == "__main__":
    unittest.main()
