# US14 - Deadlines, check_deadline_status
# White-box technique: Concolic Testing

import unittest

from ji239042056.test.deadline_base import DeadlineBase


# The short names, such as BAD_RATIO, are explained in
# symbolic_execution/check_deadline_status_paths.txt
class TestCheckDeadlineStatusConcolic(DeadlineBase):

    # Run 1: starting input, 2026-01-04T12:00:00, before half of the time is
    # used, path constraint: bug is not None AND not BAD_RATIO AND
    # read_date(now) works AND bug.status not in FINISHED_STATUSES AND
    # get_deadline(bug) works AND deadline is not None AND
    # read_date(bug.created_at) works AND current >= created AND current <=
    # deadline AND current - created <= (deadline - created) * warning_ratio
    def test_run_1(self):
        self.assertEqual(self.status_at("2026-01-04T12:00:00"), "On track")

    # Run 2: flips "current - created <= (deadline - created) * warning_ratio"
    # from run 1, new path constraint: bug is not None AND not BAD_RATIO AND
    # read_date(now) works AND bug.status not in FINISHED_STATUSES AND
    # get_deadline(bug) works AND deadline is not None AND
    # read_date(bug.created_at) works AND current >= created AND current <=
    # deadline AND current - created > (deadline - created) * warning_ratio
    def test_run_2(self):
        self.assertEqual(self.status_at("2026-01-07T08:00:00"), "Due soon")

    # Run 3: flips "current <= deadline" from run 1, new path constraint: bug
    # is not None AND not BAD_RATIO AND read_date(now) works AND bug.status not
    # in FINISHED_STATUSES AND get_deadline(bug) works AND deadline is not None
    # AND read_date(bug.created_at) works AND current >= created AND current >
    # deadline
    def test_run_3(self):
        self.assertEqual(self.status_at("2026-02-01"), "Overdue")

    # Run 4: flips "current >= created" from run 1, new path constraint: bug is
    # not None AND not BAD_RATIO AND read_date(now) works AND bug.status not in
    # FINISHED_STATUSES AND get_deadline(bug) works AND deadline is not None
    # AND read_date(bug.created_at) works AND current < created
    def test_run_4(self):
        self.assert_error("before the bug was created", self.status_at,
                          "2026-01-01T08:00:00")

    # Run 5: flips "read_date(bug.created_at) works" from run 1, new path
    # constraint: bug is not None AND not BAD_RATIO AND read_date(now) works
    # AND bug.status not in FINISHED_STATUSES AND get_deadline(bug) works AND
    # deadline is not None AND read_date(bug.created_at) raises
    def test_run_5(self):
        self.bug.deadline = "2026-01-20"
        self.bug.created_at = ""
        self.assert_error("Created date is not a valid date", self.status_at,
                          "2026-01-03")

    # Run 6: flips "deadline is not None" from run 1, new path constraint: bug
    # is not None AND not BAD_RATIO AND read_date(now) works AND bug.status not
    # in FINISHED_STATUSES AND get_deadline(bug) works AND deadline is None
    def test_run_6(self):
        self.bug.priority = "unknown"
        self.assertEqual(self.status_at("2026-01-20"), "No deadline")

    # Run 7: flips "get_deadline(bug) works" from run 1, new path constraint:
    # bug is not None AND not BAD_RATIO AND read_date(now) works AND bug.status
    # not in FINISHED_STATUSES AND get_deadline(bug) raises
    def test_run_7(self):
        self.bug.deadline = ""
        self.assert_error("Deadline is not a valid date", self.status_at,
                          "2026-01-03")

    # Run 8: flips "bug.status not in FINISHED_STATUSES" from run 1, new path
    # constraint: bug is not None AND not BAD_RATIO AND read_date(now) works
    # AND bug.status in FINISHED_STATUSES
    def test_run_8(self):
        self.bug.status = "Resolved"
        self.assertEqual(self.status_at("2026-01-20"), "Completed")

    # Run 9: flips "read_date(now) works" from run 1, new path constraint: bug
    # is not None AND not BAD_RATIO AND read_date(now) raises
    def test_run_9(self):
        self.assert_error("Current date is not a valid date", self.status_at,
                          "2026-02-30")

    # Run 10: flips "not BAD_RATIO" from run 1, new path constraint: bug is not
    # None AND BAD_RATIO
    def test_run_10(self):
        self.assert_error("Warning ratio", self.status_at, "2026-01-03",
                          "half")

    # Run 11: flips "bug is not None" from run 1, new path constraint: bug is
    # None
    def test_run_11(self):
        self.bug = None
        self.assert_error("Bug not found", self.status_at, "2026-01-03")


if __name__ == "__main__":
    unittest.main()
