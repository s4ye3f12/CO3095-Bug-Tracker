import unittest

from ji239042056.test.deadline_base import DeadlineBase


# The frames are numbered in the same order as the choices in set_deadline.txt
class TestSetDeadlineCategoryPartition(DeadlineBase):
    """US14 - category partition tests for set_deadline."""

    def assert_saved(self, deadline, reason, expected):
        self.assertIs(self.set_deadline(deadline, reason), self.bug)
        self.assertEqual(self.bug.deadline, expected)
        entry = self.bug.history[0]
        self.assertEqual(entry["action"], "Deadline set to " + expected)
        # the reason is only saved if there is one
        self.assertEqual(entry.get("reason", ""), reason.strip())

    # Technique: category partition - frame 1 <error>, Bug = not found
    def test_frame_1(self):
        self.bug = None
        self.assert_error("Bug not found", self.set_deadline, None)

    # Technique: category partition - frame 2 <error>, User account = not found
    def test_frame_2(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: category partition - frame 3 <error>, User account =
    # deactivated
    def test_frame_3(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: category partition - frame 4 <error>, User account = locked
    def test_frame_4(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: category partition - frame 5 <error>, User role = cannot set
    # deadlines
    def test_frame_5(self):
        self.user.role = "developer"
        self.assert_rejected("Your role cannot")

    # Technique: category partition - frame 6 <error>, Bug status = Resolved or
    # Closed
    def test_frame_6(self):
        self.bug.status = "Resolved"
        self.assert_rejected("when the bug is Resolved")

    # Technique: category partition - frame 7 <error>, Bug priority = no
    # default, and no deadline given
    def test_frame_7(self):
        self.bug.priority = "unknown"
        self.assert_rejected("no default deadline", deadline=None)

    # Technique: category partition - frame 8 <single>, Bug priority = no
    # default, but a deadline is given
    def test_frame_8(self):
        self.bug.priority = "unknown"
        self.assert_saved("2026-01-20", "Customer request",
                          "2026-01-20T23:59:59")

    # Technique: category partition - frame 9 <error>, Deadline = not a date
    def test_frame_9(self):
        self.assert_rejected("Deadline is not a valid date", "tomorrow")

    # Technique: category partition - frame 10 <error>, Deadline = in the past
    def test_frame_10(self):
        self.assert_rejected("cannot be in the past", "2026-01-01")

    # Technique: category partition - frame 11 <error>, Reason = blank when it
    # is needed
    def test_frame_11(self):
        self.assert_rejected("Reason is required", reason=" ")

    # Technique: category partition - frame 12, Bug = exists, User account =
    # working, User role = can set deadlines, Bug status = unfinished, Bug
    # priority = has a default, Deadline = none, Reason = blank
    def test_frame_12(self):
        self.assert_saved(None, " ",
                          "2026-01-08T09:00:00")

    # Technique: category partition - frame 13, Bug = exists, User account =
    # working, User role = can set deadlines, Bug status = unfinished, Bug
    # priority = has a default, Deadline = none, Reason = given
    def test_frame_13(self):
        self.assert_saved(None, "Customer request",
                          "2026-01-08T09:00:00")

    # Technique: category partition - frame 14, Bug = exists, User account =
    # working, User role = can set deadlines, Bug status = unfinished, Bug
    # priority = has a default, Deadline = same as the default, Reason = blank
    def test_frame_14(self):
        self.assert_saved("2026-01-08T09:00:00", " ",
                          "2026-01-08T09:00:00")

    # Technique: category partition - frame 15, Bug = exists, User account =
    # working, User role = can set deadlines, Bug status = unfinished, Bug
    # priority = has a default, Deadline = same as the default, Reason = given
    def test_frame_15(self):
        self.assert_saved("2026-01-08T09:00:00", "Customer request",
                          "2026-01-08T09:00:00")

    # Technique: category partition - frame 16, Bug = exists, User account =
    # working, User role = can set deadlines, Bug status = unfinished, Bug
    # priority = has a default, Deadline = date only, Reason = given
    def test_frame_16(self):
        self.assert_saved("2026-01-20", "Customer request",
                          "2026-01-20T23:59:59")

    # Technique: category partition - frame 17, Bug = exists, User account =
    # working, User role = can set deadlines, Bug status = unfinished, Bug
    # priority = has a default, Deadline = date and time, Reason = given
    def test_frame_17(self):
        self.assert_saved("2026-01-20T10:30:00", "Customer request",
                          "2026-01-20T10:30:00")


if __name__ == "__main__":
    unittest.main()
