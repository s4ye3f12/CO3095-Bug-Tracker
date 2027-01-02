# US14 - Deadlines, set_deadline
# White-box technique: Concolic Testing

import unittest

from ji239042056.test.deadline_base import DeadlineBase


# The short names, such as USER_OK, are explained in
# symbolic_execution/set_deadline_paths.txt
class TestSetDeadlineConcolic(DeadlineBase):

    # Run 1: starting input, a manager sets 2026-03-05 with a reason, path
    # constraint: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) works AND deadline is not
    # None AND read_date(deadline) works AND new_deadline is not None AND
    # new_deadline >= read_date(time, "Current date") AND not (new_deadline !=
    # default and is_blank(reason)) AND not is_blank(reason)
    def test_run_1(self):
        self.set_deadline("2026-03-05", "More testing")
        self.assertEqual(self.bug.deadline, "2026-03-05T23:59:59")
        self.assertEqual(self.bug.history[0]["reason"], "More testing")

    # Run 2: flips "not is_blank(reason)" from run 1, new path constraint: bug
    # is not None AND USER_OK AND bug.status not in FINISHED_STATUSES AND
    # default_deadline(bug) works AND deadline is not None AND
    # read_date(deadline) works AND new_deadline is not None AND new_deadline
    # >= read_date(time, "Current date") AND not (new_deadline != default and
    # is_blank(reason)) AND is_blank(reason)
    def test_run_2(self):
        self.set_deadline("2026-01-08T09:00:00", "")
        self.assertEqual(self.bug.deadline, "2026-01-08T09:00:00")
        self.assertNotIn("reason", self.bug.history[0])

    # Run 3: flips "not (new_deadline != default and is_blank(reason))" from
    # run 1, new path constraint: bug is not None AND USER_OK AND bug.status
    # not in FINISHED_STATUSES AND default_deadline(bug) works AND deadline is
    # not None AND read_date(deadline) works AND new_deadline is not None AND
    # new_deadline >= read_date(time, "Current date") AND (new_deadline !=
    # default and is_blank(reason))
    def test_run_3(self):
        self.assert_rejected("Reason is required", "2026-03-05", "")

    # Run 4: flips "new_deadline >= read_date(time, "Current date")" from run
    # 1, new path constraint: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) works AND deadline is not
    # None AND read_date(deadline) works AND new_deadline is not None AND
    # new_deadline < read_date(time, "Current date")
    def test_run_4(self):
        self.assert_rejected("in the past", "2025-06-30")

    # Run 5: flips "read_date(deadline) works" from run 1, new path constraint:
    # bug is not None AND USER_OK AND bug.status not in FINISHED_STATUSES AND
    # default_deadline(bug) works AND deadline is not None AND
    # read_date(deadline) raises
    def test_run_5(self):
        self.assert_rejected("Deadline is not a valid date", "20/01/2026")

    # Run 6: flips "deadline is not None" from run 1, new path constraint: bug
    # is not None AND USER_OK AND bug.status not in FINISHED_STATUSES AND
    # default_deadline(bug) works AND deadline is None AND new_deadline is None
    def test_run_6(self):
        self.bug.priority = "unknown"
        self.assert_rejected("no default deadline", None)

    # Run 7: flips "default_deadline(bug) works" from run 1, new path
    # constraint: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) raises
    def test_run_7(self):
        self.bug.created_at = "2026-13-01"
        self.assert_rejected("Created date is not a valid date")

    # Run 8: flips "bug.status not in FINISHED_STATUSES" from run 1, new path
    # constraint: bug is not None AND USER_OK AND bug.status in
    # FINISHED_STATUSES
    def test_run_8(self):
        self.bug.status = "Resolved"
        self.assert_rejected("when the bug is Resolved")

    # Run 9: flips "user.role in DEADLINE_ROLES" from run 1, new path
    # constraint: bug is not None AND user is not None AND user.active AND not
    # user.locked AND user.role not in DEADLINE_ROLES
    def test_run_9(self):
        self.user.role = "tester"
        self.assert_rejected("Your role cannot")

    # Run 10: flips "not user.locked" from run 1, new path constraint: bug is
    # not None AND user is not None AND user.active AND user.locked
    def test_run_10(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Run 11: flips "user.active" from run 1, new path constraint: bug is not
    # None AND user is not None AND not user.active
    def test_run_11(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Run 12: flips "user is not None" from run 1, new path constraint: bug is
    # not None AND user is None
    def test_run_12(self):
        self.user = None
        self.assert_rejected("User not found")

    # Run 13: flips "bug is not None" from run 1, new path constraint: bug is
    # None
    def test_run_13(self):
        self.bug = None
        self.assert_error("Bug not found", self.set_deadline, None)


if __name__ == "__main__":
    unittest.main()
