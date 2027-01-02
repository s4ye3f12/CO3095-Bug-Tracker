import unittest

from ji239042056.test.deadline_base import DeadlineBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestSetDeadlineMutation(DeadlineBase):
    """US14 - mutation testing tests for set_deadline."""

    # Technique: mutation testing - ROR, 'bug is None' changed to 'is not None'
    def test_bug_check(self):
        self.bug = None
        self.assert_error("Bug not found", self.set_deadline, None)

    # Technique: mutation testing - COR, a 'not' is added to or removed from
    # each user check, and ROR, 'is None' changed to 'is not None'
    def test_user_checks(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found")
        self.user = user
        user.active = False
        self.assert_rejected("deactivated")
        user.active = True
        user.locked = True
        self.assert_rejected("locked")
        user.locked = False
        self.assertIs(self.set_deadline("2026-01-20"), self.bug)

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the role
    # check
    def test_role_check(self):
        self.user.role = "developer"
        self.assert_rejected("Your role cannot")

    # Technique: mutation testing - ROR, 'new_deadline < now' changed to '<=',
    # '>' or '=='
    def test_earliest_deadline(self):
        self.assert_rejected("in the past", "2026-01-02T08:59:59")
        self.set_deadline("2026-01-02T09:00:00")
        self.assertEqual(self.bug.deadline, "2026-01-02T09:00:00")

    # Technique: mutation testing - AOR, 'created + timedelta' changed to '-',
    # and ABS, the number of days made negative or 0
    def test_default_deadline(self):
        for priority, expected in [("high", "2026-01-04T09:00:00"),
                                   ("medium", "2026-01-08T09:00:00"),
                                   ("low", "2026-01-15T09:00:00")]:
            with self.subTest(priority=priority):
                self.bug.priority = priority
                self.set_deadline(None)
                self.assertEqual(self.bug.deadline, expected)

    # Technique: mutation testing - ROR, 'len(text) == 10' changed to '!=', and
    # UOI, 10 changed to 9 or 11
    def test_date_only(self):
        self.set_deadline("2026-01-20")
        self.assertEqual(self.bug.deadline, "2026-01-20T23:59:59")
        self.set_deadline("2026-01-20T10:30:00")
        self.assertEqual(self.bug.deadline, "2026-01-20T10:30:00")

    # Technique: mutation testing - COR, 'and' changed to 'or' in the reason
    # check, and ROR, '!=' changed to '=='
    def test_reason(self):
        self.assert_rejected("Reason is required", reason="")
        self.set_deadline(None, "")
        self.assertEqual(self.bug.deadline, "2026-01-08T09:00:00")
        self.set_deadline("2026-01-20", "Holiday")
        self.assertEqual(self.bug.deadline, "2026-01-20T23:59:59")

    # Technique: mutation testing - COR, the 'not' removed when the reason is
    # saved
    def test_reason_saved(self):
        self.set_deadline(None, "")
        self.set_deadline(None, "Holiday")
        self.assertNotIn("reason", self.bug.history[0])
        self.assertEqual(self.bug.history[1]["reason"], "Holiday")

    # Technique: mutation testing - ROR, 'in' changed to 'not in' for finished
    # bugs and 'not in' changed to 'in' for the default
    def test_status_and_priority(self):
        self.bug.status = "Closed"
        self.assert_rejected("when the bug is Closed")
        self.bug.status = "Open"
        self.bug.priority = "unknown"
        self.assert_rejected("no default deadline", None)


if __name__ == "__main__":
    unittest.main()
