import unittest

from ji239042056.test.deadline_base import DeadlineBase


class TestCheckDeadlineStatusStatements(DeadlineBase):
    """US14 - statement coverage tests for check_deadline_status."""

    # Technique: statement coverage - runs the "Bug not found" line
    def test_bug_not_found(self):
        self.bug = None
        self.assert_error("Bug not found", self.status_at, "2026-01-03")

    # Technique: statement coverage - runs the "Warning ratio" line
    def test_ratio_not_valid(self):
        self.assert_error("Warning ratio", self.status_at, "2026-01-03", 2)

    # Technique: statement coverage - runs the "before the bug was created"
    # line
    def test_before_created(self):
        self.assert_error("before the bug", self.status_at, "2025-12-31")

    # Technique: statement coverage - runs 'return "Completed"'
    def test_completed(self):
        self.bug.status = "Resolved"
        self.assertEqual(self.status_at("2026-01-03"), "Completed")

    # Technique: statement coverage - runs 'return "No deadline"'
    def test_no_deadline(self):
        self.bug.priority = "unknown"
        self.assertEqual(self.status_at("2026-01-03"), "No deadline")

    # Technique: statement coverage - runs the other three return lines, using
    # the default deadline
    def test_default_deadline(self):
        self.assertEqual(self.status_at("2026-01-03"), "On track")
        self.assertEqual(self.status_at("2026-01-06"), "Due soon")
        self.assertEqual(self.status_at("2026-01-09"), "Overdue")

    # Technique: statement coverage - runs the last line of get_deadline, for a
    # deadline that was set
    def test_saved_deadline(self):
        self.bug.deadline = "2026-01-04T09:00:00"
        self.assertEqual(self.status_at("2026-01-05"), "Overdue")


if __name__ == "__main__":
    unittest.main()
