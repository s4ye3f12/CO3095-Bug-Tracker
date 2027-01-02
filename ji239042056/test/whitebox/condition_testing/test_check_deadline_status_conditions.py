import unittest

from ji239042056.test.deadline_base import DeadlineBase


class TestCheckDeadlineStatusConditions(DeadlineBase):
    """US14 - condition testing tests for check_deadline_status."""

    # Technique: condition testing - 'bug is None' is true, then false
    def test_bug_is_none(self):
        bug = self.bug
        self.bug = None
        self.assert_error("Bug not found", self.status_at, "2026-01-03")
        self.bug = bug
        self.assertEqual(self.status_at("2026-01-03"), "On track")

    # Technique: condition testing - the bool check, the number check and both
    # sides of the range check each cause the error, then none do
    def test_warning_ratio(self):
        for ratio in [True, "1", -0.5, 1.5]:
            with self.subTest(ratio=ratio):
                self.assert_error("Warning ratio", self.status_at,
                                  "2026-01-03", ratio)
        self.assertEqual(self.status_at("2026-01-03", 0.5), "On track")

    # Technique: condition testing - 'bug.status in FINISHED_STATUSES' is true,
    # then false
    def test_bug_finished(self):
        self.bug.status = "Closed"
        self.assertEqual(self.status_at("2026-01-09"), "Completed")
        self.bug.status = "Reopened"
        self.assertEqual(self.status_at("2026-01-09"), "Overdue")

    # Technique: condition testing - get_deadline: 'deadline is None' is true,
    # then false
    def test_saved_deadline(self):
        self.assertEqual(self.status_at("2026-01-09"), "Overdue")
        self.bug.deadline = "2026-02-01T09:00:00"
        self.assertEqual(self.status_at("2026-01-09"), "On track")

    # Technique: condition testing - 'deadline is None' is true because the
    # priority has no default, then both are false
    def test_no_deadline(self):
        self.bug.priority = "unknown"
        self.assertEqual(self.status_at("2026-01-09"), "No deadline")
        self.bug.priority = "low"
        self.assertEqual(self.status_at("2026-01-16"), "Overdue")

    # Technique: condition testing - 'current < created' is true, then false
    def test_before_created(self):
        self.assert_error("before the bug", self.status_at, "2025-12-31")
        self.assertEqual(self.status_at("2026-01-01"), "On track")

    # Technique: condition testing - 'current > deadline' and the warning check
    # are true and false
    def test_time_used(self):
        self.assertEqual(self.status_at("2026-01-08T09:00:01"), "Overdue")
        self.assertEqual(self.status_at("2026-01-08T09:00:00"), "Due soon")
        self.assertEqual(self.status_at("2026-01-02"), "On track")


if __name__ == "__main__":
    unittest.main()
