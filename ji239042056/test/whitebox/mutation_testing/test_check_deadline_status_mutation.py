import unittest

from ji239042056.test.deadline_base import DeadlineBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestCheckDeadlineStatusMutation(DeadlineBase):
    """US14 - mutation testing tests for check_deadline_status."""

    # Technique: mutation testing - ROR, 'bug is None' changed to 'is not None'
    def test_bug_check(self):
        self.bug = None
        self.assert_error("Bug not found", self.status_at, "2026-01-03")

    # Technique: mutation testing - ROR, '0 <= warning_ratio <= 1' changed to
    # '<' on either side, and UOI, 0 or 1 changed by 1
    def test_ratio_limits(self):
        for ratio in [-0.1, 1.1]:
            with self.subTest(ratio=ratio):
                self.assert_error("Warning ratio", self.status_at,
                                  "2026-01-03", ratio)
        self.assertEqual(self.status_at("2026-01-02", 0), "Due soon")
        self.assertEqual(self.status_at("2026-01-02", 1), "On track")

    # Technique: mutation testing - COR, an 'or' changed to 'and' or a 'not'
    # removed in the ratio check
    def test_ratio_type(self):
        self.assert_error("Warning ratio", self.status_at, "2026-01-03", True)
        self.assert_error("Warning ratio", self.status_at, "2026-01-03", "1")

    # Technique: mutation testing - ROR, 'current < created' changed to '<=',
    # '>' or '=='
    def test_created_limit(self):
        self.assert_error("before the bug", self.status_at,
                          "2026-01-01T08:59:59")
        self.assertEqual(self.status_at("2026-01-01T09:00:00"), "On track")

    # Technique: mutation testing - ROR, 'current > deadline' changed to '>=',
    # '<' or '=='
    def test_deadline_limit(self):
        self.assertEqual(self.status_at("2026-01-08T09:00:00"), "Due soon")
        self.assertEqual(self.status_at("2026-01-08T09:00:01"), "Overdue")
        self.assertEqual(self.status_at("2026-01-08T09:00:02"), "Overdue")

    # Technique: mutation testing - ROR, the last '>' changed to '>=' or '<',
    # and AOR, a '-' changed to '+' or the '*' changed to '/'
    def test_warning_limit(self):
        self.assertEqual(self.status_at("2026-01-04T21:00:00"), "On track")
        self.assertEqual(self.status_at("2026-01-04T21:00:01"), "Due soon")
        self.assertEqual(self.status_at("2026-01-04T21:00:02"), "Due soon")

    # Technique: mutation testing - AOR, 'created + timedelta' changed to '-',
    # and ABS, the number of days made negative
    def test_default_deadline(self):
        self.bug.priority = "low"
        self.assertEqual(self.status_at("2026-01-15T09:00:00"), "Due soon")
        self.assertEqual(self.status_at("2026-01-15T09:00:01"), "Overdue")

    # Technique: mutation testing - ROR, 'deadline is None' changed to 'is not
    # None', and 'in' or 'not in' changed to the opposite
    def test_other_checks(self):
        self.bug.deadline = "2026-01-03T09:00:00"
        self.assertEqual(self.status_at("2026-01-04"), "Overdue")
        self.bug.deadline = None
        self.bug.priority = "unknown"
        self.assertEqual(self.status_at("2026-01-04"), "No deadline")
        self.bug.status = "Closed"
        self.assertEqual(self.status_at("2026-01-04"), "Completed")


if __name__ == "__main__":
    unittest.main()
