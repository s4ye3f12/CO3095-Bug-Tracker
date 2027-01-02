import unittest

from ji239042056.test.search_bugs_base import SearchBugsBase


class TestSearchBugsEquivalence(SearchBugsBase):
    """US15 - equivalence partitioning tests for search_bugs."""

    # Technique: equivalence partitioning - valid class, no filters
    def test_no_filters(self):
        first = self.add_bug()
        second = self.add_bug(status="Closed")
        self.assert_found([first, second])

    # Technique: equivalence partitioning - valid class, nothing to find
    def test_no_matches(self):
        self.assert_found([])
        self.add_bug()
        self.assert_found([], status="Closed")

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
    def test_roles_that_can_search(self):
        bug = self.add_bug()
        for role in ["team member", "tester", "developer", "project manager",
                     "admin"]:
            with self.subTest(role=role):
                self.user.role = role
                self.assert_found([bug])

    # Technique: equivalence partitioning - invalid class for role
    def test_unknown_role(self):
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")

    # Technique: equivalence partitioning - valid classes for status
    def test_status(self):
        opened = self.add_bug()
        closed = self.add_bug(status="Closed")
        self.add_bug(status="Resolved")
        self.assert_found([opened], status="Open")
        self.assert_found([opened, closed], status=["Open", "Closed"])

    # Technique: equivalence partitioning - valid classes for severity
    def test_severity(self):
        low = self.add_bug(severity="low")
        high = self.add_bug()
        self.add_bug(severity="medium")
        self.assert_found([low], severity="low")
        self.assert_found([low, high], severity=["low", "high"])

    # Technique: equivalence partitioning - invalid classes for status
    def test_invalid_status(self):
        for status in ["Finished", "open", "", 5, ["Open", "Finished"]]:
            with self.subTest(status=status):
                self.assert_rejected("Status is not valid", status=status)

    # Technique: equivalence partitioning - invalid classes for severity
    def test_invalid_severity(self):
        for severity in ["urgent", "HIGH", ["low", "bad"]]:
            with self.subTest(severity=severity):
                self.assert_rejected("Severity is not valid",
                                     severity=severity)

    # Technique: equivalence partitioning - valid classes for assignee
    def test_assignee(self):
        amy = self.add_bug(assignee="Amy")
        nobody = self.add_bug()
        for name in ["Amy", "amy", " AMY "]:
            with self.subTest(name=name):
                self.assert_found([amy], assignee=name)
        self.assert_found([nobody], assignee="Unassigned")
        self.assert_found([], assignee="ben")

    # Technique: equivalence partitioning - invalid class for assignee
    def test_blank_assignee(self):
        self.assert_rejected("Assignee cannot be blank", assignee="  ")

    # Technique: equivalence partitioning - valid classes for the date range
    def test_dates(self):
        old = self.add_bug(created_at="2026-01-01T12:00:00")
        new = self.add_bug(created_at="2026-01-20T12:00:00")
        self.assert_found([new], date_from="2026-01-10")
        self.assert_found([old], date_to="2026-01-10")
        self.assert_found([new, old], date_from="2026-01-01",
                          date_to="2026-01-31")

    # Technique: equivalence partitioning - invalid classes for dates
    def test_invalid_dates(self):
        for date in ["", "yesterday", "2026-02-30", "10/01/2026", 20260110]:
            with self.subTest(date=date):
                self.assert_rejected("From date is not", date_from=date)
                self.assert_rejected("To date is not", date_to=date)

    # Technique: equivalence partitioning - valid classes for keyword
    def test_keyword(self):
        title = self.add_bug(title="Payment fails")
        description = self.add_bug(description="The PAYMENT page is empty")
        comment = self.add_bug()
        self.add_comment(comment, "Same as the payment bug")
        self.add_bug()
        for keyword in ["payment", "PAYMENT", "  Payment  "]:
            with self.subTest(keyword=keyword):
                self.assert_found([title, description, comment],
                                  keyword=keyword)

    # Technique: equivalence partitioning - invalid class, blank keyword
    def test_blank_keyword(self):
        self.add_bug()
        for keyword in ["", "   "]:
            with self.subTest(keyword=keyword):
                self.assert_rejected("Keyword cannot be blank",
                                     keyword=keyword)

    # Technique: equivalence partitioning - invalid class, keyword is not text
    def test_keyword_not_text(self):
        self.add_bug()
        for keyword in [5, 0, True, ["login"]]:
            with self.subTest(keyword=keyword):
                self.assert_rejected("Keyword must be text", keyword=keyword)

    # Technique: equivalence partitioning - users who can see a private bug
    def test_private_bug_is_visible(self):
        bug = self.add_bug(private=True, reporter="rob", assignee="amy")
        for username, role in [("rob", "tester"), ("amy", "developer"),
                               ("pat", "project manager"), ("ada", "admin")]:
            with self.subTest(username=username):
                self.user.username = username
                self.user.role = role
                self.assert_found([bug])

    # Technique: equivalence partitioning - users who cannot see a private bug
    def test_private_bug_is_hidden(self):
        self.add_bug(private=True, reporter="rob", assignee="amy")
        public = self.add_bug()
        for role in ["team member", "tester", "developer"]:
            with self.subTest(role=role):
                self.user.role = role
                self.assert_found([public])

    # Technique: equivalence partitioning - order for different times
    def test_newest_first(self):
        middle = self.add_bug(created_at="2026-01-10T12:00:00")
        oldest = self.add_bug(created_at="2026-01-01T12:00:00")
        newest = self.add_bug(created_at="2026-01-20T12:00:00")
        self.assert_found([newest, middle, oldest])

    # Technique: equivalence partitioning - order for the same time
    def test_same_time_uses_bug_id(self):
        ten = self.add_bug(bug_id="BUG-10")
        two = self.add_bug(bug_id="BUG-2")
        one = self.add_bug(bug_id="BUG-1")
        self.assert_found([one, two, ten])


if __name__ == "__main__":
    unittest.main()
