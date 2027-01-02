# US14 - Deadlines, check_deadline_status
# White-box technique: Symbolic Execution

import unittest

from ji239042056.test.deadline_base import DeadlineBase


# The path tree and the meaning of the short names, such as BAD_RATIO, are in
# check_deadline_status_paths.txt
class TestCheckDeadlineStatusSymbolic(DeadlineBase):

    # Path 1: bug is None
    def test_path_1(self):
        self.bug = None
        self.assert_error("Bug not found", self.status_at, "2026-01-03")

    # Path 2: bug is not None AND BAD_RATIO
    def test_path_2(self):
        self.assert_error("Warning ratio", self.status_at, "2026-01-03", 1.5)

    # Path 3: bug is not None AND not BAD_RATIO AND read_date(now) raises
    def test_path_3(self):
        self.assert_error("Current date is not a valid date", self.status_at,
                          "today")

    # Path 4: bug is not None AND not BAD_RATIO AND read_date(now) works AND
    # bug.status in FINISHED_STATUSES
    def test_path_4(self):
        self.bug.status = "Closed"
        self.assertEqual(self.status_at("2026-01-20"), "Completed")

    # Path 5: bug is not None AND not BAD_RATIO AND read_date(now) works AND
    # bug.status not in FINISHED_STATUSES AND get_deadline(bug) raises
    def test_path_5(self):
        self.bug.deadline = "bad"
        self.assert_error("Deadline is not a valid date", self.status_at,
                          "2026-01-03")

    # Path 6: bug is not None AND not BAD_RATIO AND read_date(now) works AND
    # bug.status not in FINISHED_STATUSES AND get_deadline(bug) works AND
    # deadline is None
    def test_path_6(self):
        self.bug.priority = "unknown"
        self.assertEqual(self.status_at("2026-01-20"), "No deadline")

    # Path 7: bug is not None AND not BAD_RATIO AND read_date(now) works AND
    # bug.status not in FINISHED_STATUSES AND get_deadline(bug) works AND
    # deadline is not None AND read_date(bug.created_at) raises
    def test_path_7(self):
        self.bug.deadline = "2026-01-20"
        self.bug.created_at = "bad"
        self.assert_error("Created date is not a valid date", self.status_at,
                          "2026-01-03")

    # Path 8: bug is not None AND not BAD_RATIO AND read_date(now) works AND
    # bug.status not in FINISHED_STATUSES AND get_deadline(bug) works AND
    # deadline is not None AND read_date(bug.created_at) works AND current <
    # created
    def test_path_8(self):
        self.assert_error("before the bug was created", self.status_at,
                          "2025-12-31")

    # Path 9: bug is not None AND not BAD_RATIO AND read_date(now) works AND
    # bug.status not in FINISHED_STATUSES AND get_deadline(bug) works AND
    # deadline is not None AND read_date(bug.created_at) works AND current >=
    # created AND current > deadline
    def test_path_9(self):
        self.assertEqual(self.status_at("2026-01-09"), "Overdue")

    # Path 10: bug is not None AND not BAD_RATIO AND read_date(now) works AND
    # bug.status not in FINISHED_STATUSES AND get_deadline(bug) works AND
    # deadline is not None AND read_date(bug.created_at) works AND current >=
    # created AND current <= deadline AND current - created > (deadline -
    # created) * warning_ratio
    def test_path_10(self):
        self.assertEqual(self.status_at("2026-01-06"), "Due soon")

    # Path 11: bug is not None AND not BAD_RATIO AND read_date(now) works AND
    # bug.status not in FINISHED_STATUSES AND get_deadline(bug) works AND
    # deadline is not None AND read_date(bug.created_at) works AND current >=
    # created AND current <= deadline AND current - created <= (deadline -
    # created) * warning_ratio
    def test_path_11(self):
        self.assertEqual(self.status_at("2026-01-02"), "On track")


if __name__ == "__main__":
    unittest.main()
