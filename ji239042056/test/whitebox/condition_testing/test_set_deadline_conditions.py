import unittest

from ji239042056.test.deadline_base import DeadlineBase


class TestSetDeadlineConditions(DeadlineBase):
    """US14 - condition testing tests for set_deadline."""

    def assert_saved(self, deadline="2026-01-20"):
        self.set_deadline(deadline)
        self.assertEqual(self.bug.deadline[:10], "2026-01-20")

    # Technique: condition testing - 'bug is None' is true, then false
    def test_bug_is_none(self):
        bug = self.bug
        self.bug = None
        self.assert_error("Bug not found", self.set_deadline, "2026-01-20")
        self.bug = bug
        self.assert_saved()

    # Technique: condition testing - 'user is None' is true, then false
    def test_user_is_none(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found")
        self.user = user
        self.assert_saved()

    # Technique: condition testing - 'not user.active' is true, then false
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")
        self.user.active = True
        self.assert_saved()

    # Technique: condition testing - 'user.locked' is true, then false
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")
        self.user.locked = False
        self.assert_saved()

    # Technique: condition testing - 'user.role not in DEADLINE_ROLES' is true,
    # then false
    def test_role_not_allowed(self):
        role = self.user.role
        self.user.role = "developer"
        self.assert_rejected("Your role cannot")
        self.user.role = role
        self.assert_saved()

    # Technique: condition testing - 'bug.status in FINISHED_STATUSES' is true,
    # then false
    def test_bug_finished(self):
        self.bug.status = "Resolved"
        self.assert_rejected("when the bug is Resolved")
        self.bug.status = "Reopened"
        self.assert_saved()

    # Technique: condition testing - 'deadline is None' is true, then false
    def test_deadline_is_none(self):
        self.set_deadline(None)
        self.assertEqual(self.bug.deadline, "2026-01-08T09:00:00")
        self.assert_saved()

    # Technique: condition testing - default_deadline: the priority check is
    # true, so 'new_deadline is None' is true, then both are false
    def test_no_default(self):
        self.bug.priority = "unknown"
        self.assert_rejected("no default deadline", None)
        self.bug.priority = "medium"
        self.set_deadline(None)
        self.assertEqual(self.bug.deadline, "2026-01-08T09:00:00")

    # Technique: condition testing - read_date: 'len(text) == 10' is true, then
    # false
    def test_date_length(self):
        self.assert_saved("2026-01-20")
        self.assert_saved("2026-01-20T10:30:00")
        self.assertEqual(self.bug.deadline, "2026-01-20T10:30:00")

    # Technique: condition testing - 'new_deadline < ...' is true, then false
    def test_in_the_past(self):
        self.assert_rejected("in the past", "2026-01-01")
        self.assert_saved()

    # Technique: condition testing - 'new_deadline != default' is true with the
    # reason check both true and false, then it is false
    def test_reason_needed(self):
        self.assert_rejected("Reason is required", reason="")
        self.assert_saved()
        self.set_deadline("2026-01-08T09:00:00", "")
        self.assertEqual(self.bug.deadline, "2026-01-08T09:00:00")

    # Technique: condition testing - 'not is_blank(reason)' is true, then false
    # when saving
    def test_reason_saved(self):
        self.set_deadline(None, "Holiday")
        self.set_deadline(None, "")
        self.assertEqual(self.bug.history[0]["reason"], "Holiday")
        self.assertNotIn("reason", self.bug.history[1])


if __name__ == "__main__":
    unittest.main()
