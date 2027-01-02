# US14 - Deadlines, set_deadline
# White-box technique: Symbolic Execution

import unittest

from ji239042056.test.deadline_base import DeadlineBase


# The path tree and the meaning of the short names, such as USER_OK, are in
# set_deadline_paths.txt
class TestSetDeadlineSymbolic(DeadlineBase):

    # Path 1: bug is None
    def test_path_1(self):
        self.bug = None
        self.assert_error("Bug not found", self.set_deadline, None)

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
    # user.locked AND user.role not in DEADLINE_ROLES
    def test_path_5(self):
        self.user.role = "developer"
        self.assert_rejected("Your role cannot")

    # Path 6: bug is not None AND USER_OK AND bug.status in FINISHED_STATUSES
    def test_path_6(self):
        self.bug.status = "Closed"
        self.assert_rejected("when the bug is Closed")

    # Path 7: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) raises
    def test_path_7(self):
        self.bug.created_at = "bad"
        self.assert_rejected("Created date is not a valid date")

    # Path 8: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) works AND deadline is None
    # AND new_deadline is None
    def test_path_8(self):
        self.bug.priority = "unknown"
        self.assert_rejected("no default deadline", None)

    # Path 9: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) works AND deadline is None
    # AND new_deadline is not None AND new_deadline < read_date(time, "Current
    # date")
    def test_path_9(self):
        self.bug.created_at = "2025-12-01T09:00:00"
        self.assert_rejected("in the past", None)

    # Path 10: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) works AND deadline is None
    # AND new_deadline is not None AND new_deadline >= read_date(time, "Current
    # date") AND not (new_deadline != default and is_blank(reason)) AND not
    # is_blank(reason)
    def test_path_10(self):
        self.set_deadline(None, "Holiday")
        self.assertEqual(self.bug.deadline, "2026-01-08T09:00:00")
        self.assertEqual(self.bug.history[0]["reason"], "Holiday")

    # Path 11: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) works AND deadline is None
    # AND new_deadline is not None AND new_deadline >= read_date(time, "Current
    # date") AND not (new_deadline != default and is_blank(reason)) AND
    # is_blank(reason)
    def test_path_11(self):
        self.set_deadline(None, "")
        self.assertEqual(self.bug.deadline, "2026-01-08T09:00:00")
        self.assertNotIn("reason", self.bug.history[0])

    # Path 12: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) works AND deadline is not
    # None AND read_date(deadline) raises
    def test_path_12(self):
        self.assert_rejected("Deadline is not a valid date", "tomorrow")

    # Path 13: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) works AND deadline is not
    # None AND read_date(deadline) works AND new_deadline is not None AND
    # new_deadline < read_date(time, "Current date")
    def test_path_13(self):
        self.assert_rejected("in the past", "2026-01-01")

    # Path 14: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) works AND deadline is not
    # None AND read_date(deadline) works AND new_deadline is not None AND
    # new_deadline >= read_date(time, "Current date") AND (new_deadline !=
    # default and is_blank(reason))
    def test_path_14(self):
        self.assert_rejected("Reason is required", "2026-01-20", "")

    # Path 15: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) works AND deadline is not
    # None AND read_date(deadline) works AND new_deadline is not None AND
    # new_deadline >= read_date(time, "Current date") AND not (new_deadline !=
    # default and is_blank(reason)) AND not is_blank(reason)
    def test_path_15(self):
        self.set_deadline("2026-01-20", "Holiday")
        self.assertEqual(self.bug.deadline, "2026-01-20T23:59:59")
        self.assertEqual(self.bug.history[0]["reason"], "Holiday")

    # Path 16: bug is not None AND USER_OK AND bug.status not in
    # FINISHED_STATUSES AND default_deadline(bug) works AND deadline is not
    # None AND read_date(deadline) works AND new_deadline is not None AND
    # new_deadline >= read_date(time, "Current date") AND not (new_deadline !=
    # default and is_blank(reason)) AND is_blank(reason)
    def test_path_16(self):
        self.set_deadline("2026-01-08T09:00:00", "")
        self.assertEqual(self.bug.deadline, "2026-01-08T09:00:00")
        self.assertNotIn("reason", self.bug.history[0])


if __name__ == "__main__":
    unittest.main()
