import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.deadline_base import NOW, DeadlineBase


class TestDeadlineEquivalence(DeadlineBase):
    """US14 - equivalence partitioning tests for the deadline functions."""

    # Technique: equivalence partitioning - valid class for every input
    def test_valid_deadline(self):
        self.assertIs(self.set_deadline("2026-01-20T12:00:00"), self.bug)
        self.assertEqual(self.bug.deadline, "2026-01-20T12:00:00")

    # Technique: equivalence partitioning - valid class, date without a time
    def test_date_only_means_end_of_day(self):
        self.set_deadline("2026-01-20")
        self.assertEqual(self.bug.deadline, "2026-01-20T23:59:59")

    # Technique: equivalence partitioning - valid class, checking the history
    def test_history_entry_is_added(self):
        self.set_deadline("2026-01-20", "  Release moved  ")
        self.assertEqual(self.bug.history, [{
            "action": "Deadline set to 2026-01-20T23:59:59",
            "user": "jen",
            "time": NOW,
            "reason": "Release moved"}])

    # Technique: equivalence partitioning - valid class, default deadline used
    def test_default_does_not_need_a_reason(self):
        for deadline in [None, "2026-01-08T09:00:00"]:
            with self.subTest(deadline=deadline):
                self.bug = self.make_bug()
                self.set_deadline(deadline, None)
                self.assertEqual(self.bug.deadline, "2026-01-08T09:00:00")
                self.assertNotIn("reason", self.bug.history[0])

    # Technique: equivalence partitioning - invalid classes for reason
    def test_missing_reason(self):
        for reason in [None, "", "   "]:
            with self.subTest(reason=reason):
                self.assert_rejected("Reason is required", reason=reason)

    # Technique: equivalence partitioning - invalid classes for deadline
    def test_invalid_deadline(self):
        for deadline in ["", "tomorrow", "20/01/2026", "2026-02-30",
                         "2026-01-20T25:00:00", 20260120]:
            with self.subTest(deadline=deadline):
                self.assert_rejected("Deadline is not a valid date", deadline)

    # Technique: equivalence partitioning - invalid class, deadline in the past
    def test_past_deadline(self):
        self.assert_rejected("in the past", "2025-12-01")

    # Technique: equivalence partitioning - invalid class for bug
    def test_missing_bug(self):
        self.assert_error("Bug not found", BugWorkflow.set_deadline,
                          None, self.user, "2026-01-20", "Reason")
        self.assert_error("Bug not found", BugWorkflow.check_deadline_status,
                          None, NOW, 0.5)

    # Technique: equivalence partitioning - invalid class for user
    def test_missing_user(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: equivalence partitioning - invalid class for account state
    def test_deactivated_user(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: equivalence partitioning - invalid class for account state
    def test_locked_user(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: equivalence partitioning - valid classes for role
    def test_roles_that_can_set_deadlines(self):
        for role in ["project manager", "admin"]:
            with self.subTest(role=role):
                self.user.role = role
                self.set_deadline("2026-01-20")
                self.assertEqual(self.bug.deadline, "2026-01-20T23:59:59")

    # Technique: equivalence partitioning - invalid classes for role
    def test_roles_that_cannot_set_deadlines(self):
        for role in ["team member", "tester", "developer"]:
            with self.subTest(role=role):
                self.user.role = role
                self.assert_rejected("Your role cannot")

    # Technique: equivalence partitioning - invalid classes for bug status
    def test_finished_bugs(self):
        for status in ["Resolved", "Closed"]:
            with self.subTest(status=status):
                self.bug.status = status
                self.assert_rejected("when the bug is " + status)

    # Technique: equivalence partitioning - one value from each time class
    def test_flag_for_each_time(self):
        cases = [("2026-01-02T09:00:00", "On track"),
                 ("2026-01-06T09:00:00", "Due soon"),
                 ("2026-01-15T09:00:00", "Overdue")]
        for now, expected in cases:
            with self.subTest(now=now):
                self.assertEqual(self.status_at(now), expected)

    # Technique: equivalence partitioning - valid class, a deadline that was
    # set
    def test_flag_uses_the_new_deadline(self):
        self.assertEqual(self.status_at("2026-01-09"), "Overdue")
        self.set_deadline("2026-01-31")
        self.assertEqual(self.status_at("2026-01-09"), "On track")

    # Technique: equivalence partitioning - invalid classes for warning ratio
    def test_invalid_warning_ratio(self):
        for ratio in [-1, 5, "0.5", None, True, float("nan")]:
            with self.subTest(ratio=ratio):
                self.assert_error("Warning ratio", self.status_at, NOW, ratio)

    # Technique: equivalence partitioning - invalid classes for current date
    def test_invalid_current_date(self):
        for now in ["", "today", None]:
            with self.subTest(now=now):
                self.assert_error("Current date is not a valid date",
                                  self.status_at, now)


if __name__ == "__main__":
    unittest.main()
