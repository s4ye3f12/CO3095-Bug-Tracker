import unittest

from ji239042056.test.deadline_base import DeadlineBase


class TestSetDeadlineStatements(DeadlineBase):
    """US14 - statement coverage tests for set_deadline."""

    # Technique: statement coverage - runs the "Bug not found" line
    def test_bug_not_found(self):
        self.bug = None
        self.assert_error("Bug not found", self.set_deadline, None)

    # Technique: statement coverage - runs the "User not found" line
    def test_user_not_found(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: statement coverage - runs the "account has been deactivated"
    # line
    def test_user_deactivated(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: statement coverage - runs the "account is locked" line
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: statement coverage - runs the "Your role cannot" line
    def test_role_not_allowed(self):
        self.user.role = "developer"
        self.assert_rejected("Your role cannot")

    # Technique: statement coverage - runs the error line for a finished bug
    def test_bug_finished(self):
        self.bug.status = "Closed"
        self.assert_rejected("when the bug is Closed")

    # Technique: statement coverage - runs the error line in read_date
    def test_deadline_not_a_date(self):
        self.assert_rejected("Deadline is not a valid date", "tomorrow")

    # Technique: statement coverage - runs 'return None' in default_deadline
    # and the "no default" line
    def test_no_default(self):
        self.bug.priority = "unknown"
        self.assert_rejected("There is no default", None)

    # Technique: statement coverage - runs the "in the past" and "Reason is
    # required" lines
    def test_deadline_errors(self):
        self.assert_rejected("in the past", "2026-01-01")
        self.assert_rejected("Reason is required", "2026-01-20", "")

    # Technique: statement coverage - runs the lines that use the default and
    # save the deadline
    def test_default_deadline(self):
        self.set_deadline(None, None)
        self.assertEqual(self.bug.deadline, "2026-01-08T09:00:00")
        self.assertNotIn("reason", self.bug.history[0])

    # Technique: statement coverage - runs the line that adds the end of the
    # day, and the line that saves the reason
    def test_new_deadline(self):
        self.set_deadline("2026-01-20", " Holiday ")
        self.assertEqual(self.bug.deadline, "2026-01-20T23:59:59")
        self.assertEqual(self.bug.history[0]["reason"], "Holiday")


if __name__ == "__main__":
    unittest.main()
