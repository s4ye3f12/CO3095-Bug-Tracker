import unittest

from ji239042056.test.deadline_base import DeadlineBase


# The frames are numbered in the same order as the choices in
# check_deadline_status.txt
class TestDeadlineStatusCategoryPartition(DeadlineBase):
    """US14 - category partition tests for check_deadline_status."""

    # Technique: category partition - frame 1 <error>, Bug = not found
    def test_frame_1(self):
        self.bug = None
        self.assert_error("Bug not found", self.status_at, "2026-01-03")

    # Technique: category partition - frame 2 <error>, Warning ratio = not a
    # number
    def test_frame_2(self):
        self.assert_error("Warning ratio must be", self.status_at,
                          "2026-01-03", "0.5")

    # Technique: category partition - frame 3 <error>, Warning ratio = True or
    # False
    def test_frame_3(self):
        self.assert_error("Warning ratio must be", self.status_at,
                          "2026-01-03", True)

    # Technique: category partition - frame 4 <error>, Warning ratio = below 0
    def test_frame_4(self):
        self.assert_error("Warning ratio must be", self.status_at,
                          "2026-01-03", -0.1)

    # Technique: category partition - frame 5 <error>, Warning ratio = above 1
    def test_frame_5(self):
        self.assert_error("Warning ratio must be", self.status_at,
                          "2026-01-03", 1.1)

    # Technique: category partition - frame 6 <single>, Warning ratio = exactly
    # 0
    def test_frame_6(self):
        # one second is enough to be past the warning point
        self.assertEqual(self.status_at("2026-01-01T09:00:01", 0), "Due soon")

    # Technique: category partition - frame 7 <single>, Warning ratio = exactly
    # 1
    def test_frame_7(self):
        # the bug is never due soon, it goes from on track to overdue
        self.assertEqual(self.status_at("2026-01-08T09:00:00", 1), "On track")

    # Technique: category partition - frame 8 <error>, Current date = not a
    # date
    def test_frame_8(self):
        self.assert_error("Current date is not", self.status_at, "today")

    # Technique: category partition - frame 9 <error>, Current date = before
    # the bug was created
    def test_frame_9(self):
        self.assert_error("before the bug was created", self.status_at,
                          "2025-12-31")

    # Technique: category partition - frame 10 <single>, Bug status = Resolved
    # or Closed
    def test_frame_10(self):
        self.bug.status = "Closed"
        self.assertEqual(self.status_at("2026-02-01"), "Completed")

    # Technique: category partition - frame 11 <single>, Deadline = none
    def test_frame_11(self):
        self.bug.priority = "unknown"
        self.assertEqual(self.status_at("2026-02-01"), "No deadline")

    # Technique: category partition - frame 12, Bug = exists, Warning ratio =
    # between 0 and 1, Current date = before the warning point, Bug status =
    # unfinished, Deadline = set by a manager
    def test_frame_12(self):
        self.bug.deadline = "2026-01-11T09:00:00"
        self.assertEqual(self.status_at("2026-01-05"), "On track")

    # Technique: category partition - frame 13, Bug = exists, Warning ratio =
    # between 0 and 1, Current date = before the warning point, Bug status =
    # unfinished, Deadline = from the priority
    def test_frame_13(self):
        self.assertEqual(self.status_at("2026-01-03"), "On track")

    # Technique: category partition - frame 14, Bug = exists, Warning ratio =
    # between 0 and 1, Current date = after the warning point, Bug status =
    # unfinished, Deadline = set by a manager
    def test_frame_14(self):
        self.bug.deadline = "2026-01-11T09:00:00"
        self.assertEqual(self.status_at("2026-01-09"), "Due soon")

    # Technique: category partition - frame 15, Bug = exists, Warning ratio =
    # between 0 and 1, Current date = after the warning point, Bug status =
    # unfinished, Deadline = from the priority
    def test_frame_15(self):
        self.assertEqual(self.status_at("2026-01-06"), "Due soon")

    # Technique: category partition - frame 16, Bug = exists, Warning ratio =
    # between 0 and 1, Current date = after the deadline, Bug status =
    # unfinished, Deadline = set by a manager
    def test_frame_16(self):
        self.bug.deadline = "2026-01-11T09:00:00"
        self.assertEqual(self.status_at("2026-01-12"), "Overdue")

    # Technique: category partition - frame 17, Bug = exists, Warning ratio =
    # between 0 and 1, Current date = after the deadline, Bug status =
    # unfinished, Deadline = from the priority
    def test_frame_17(self):
        self.assertEqual(self.status_at("2026-01-08"), "Overdue")


if __name__ == "__main__":
    unittest.main()
