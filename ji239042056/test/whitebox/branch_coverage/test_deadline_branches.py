import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.deadline_base import NOW, DeadlineBase


class TestDeadlineBranches(DeadlineBase):
    """US14 - branch coverage tests for the deadline functions."""

    # Technique: branch coverage - 'len(text) == 10' is true, then false
    def test_read_date_length(self):
        self.assertEqual(BugWorkflow.read_date("2026-01-20", "Date").hour, 23)
        self.assertEqual(BugWorkflow.read_date(NOW, "Date").hour, 9)

    # Technique: branch coverage - except branch, TypeError and ValueError
    def test_read_date_errors(self):
        for text in [None, "bad"]:
            with self.subTest(text=text):
                self.assert_error("Date is not a valid date",
                                  BugWorkflow.read_date, text, "Date")

    # Technique: branch coverage - DEADLINE_DAYS check is true, then false
    def test_default_deadline(self):
        self.assertIsNone(BugWorkflow.default_deadline(self.make_bug("bad")))
        self.assertEqual(BugWorkflow.default_deadline(self.bug).day, 8)

    # Technique: branch coverage - 'deadline is None' in get_deadline is true,
    # then false
    def test_get_deadline(self):
        self.assertEqual(BugWorkflow.get_deadline(self.bug).day, 8)
        self.bug.deadline = "2026-01-20"
        self.assertEqual(BugWorkflow.get_deadline(self.bug).day, 20)

    # Technique: branch coverage - 'bug is None' is true in both functions
    def test_bug_is_none(self):
        self.bug = None
        self.assert_error("Bug not found", self.set_deadline, "2026-01-20")
        self.assert_error("Bug not found", self.status_at, NOW)

    # Technique: branch coverage - 'user is None' is true
    def test_user_is_none(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: branch coverage - 'not user.active' is true
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: branch coverage - 'user.locked' is true
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: branch coverage - DEADLINE_ROLES check is true
    def test_role_not_allowed(self):
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")

    # Technique: branch coverage - FINISHED_STATUSES check is true in both
    def test_bug_is_finished(self):
        self.bug.status = "Closed"
        self.assert_rejected("when the bug is Closed")
        self.assertEqual(self.status_at(NOW), "Completed")

    # Technique: branch coverage - 'new_deadline is None' is true
    def test_no_default_deadline(self):
        self.bug.priority = "bad"
        self.assert_rejected("no default deadline", None)

    # Technique: branch coverage - past check is true for a default deadline
    def test_default_deadline_has_passed(self):
        self.bug.created_at = "2025-01-01T09:00:00"
        self.assert_rejected("in the past", None)

    # Technique: branch coverage - reason check is true
    def test_reason_is_blank(self):
        self.assert_rejected("Reason is required", reason=" ")

    # Technique: branch coverage - 'deadline is None' is true and no reason is
    # stored, every other check is false
    def test_default_without_a_reason(self):
        self.set_deadline(None, None)
        self.assertNotIn("reason", self.bug.history[0])

    # Technique: branch coverage - 'deadline is None' is false and the reason
    # is stored
    def test_new_deadline_with_a_reason(self):
        self.set_deadline("2026-01-20", "Release moved")
        self.assertEqual(self.bug.history[0]["reason"], "Release moved")

    # Technique: branch coverage - each part of the warning ratio check is true
    def test_warning_ratio_parts(self):
        for ratio in [True, "bad", 2]:
            with self.subTest(ratio=ratio):
                self.assert_error("Warning ratio", self.status_at, NOW, ratio)

    # Technique: branch coverage - 'deadline is None' is true
    def test_status_without_a_deadline(self):
        self.bug.priority = "bad"
        self.assertEqual(self.status_at(NOW), "No deadline")

    # Technique: branch coverage - 'current < created' is true
    def test_current_before_created(self):
        self.assert_error("before the bug was created", self.status_at,
                          "2025-01-01")

    # Technique: branch coverage - created date on the bug is broken
    def test_broken_created_date(self):
        self.bug.created_at = "bad"
        self.assert_error("Created date is not", self.status_at, NOW)

    # Technique: branch coverage - the last three results
    def test_time_branches(self):
        self.assertEqual(self.status_at("2026-02-01"), "Overdue")
        self.assertEqual(self.status_at("2026-01-07"), "Due soon")
        self.assertEqual(self.status_at("2026-01-02"), "On track")


if __name__ == "__main__":
    unittest.main()
