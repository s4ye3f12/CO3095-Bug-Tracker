import unittest

from ji239042056.test.search_bugs_base import SearchBugsBase


class TestSearchBugsStatements(SearchBugsBase):
    """US15 - statement coverage tests for search_bugs."""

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
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")

    # Technique: statement coverage - runs each error line for a filter that is
    # not valid
    def test_filter_errors(self):
        self.assert_rejected("Status list is empty", status=[])
        self.assert_rejected("Status is not valid", status="Done")
        self.assert_rejected("Assignee cannot be blank", assignee="")
        self.assert_rejected("From date cannot be after",
                             date_from="2026-01-02", date_to="2026-01-01")

    # Technique: statement coverage - runs the "Keyword must be text" line
    def test_keyword_not_text(self):
        self.assert_rejected("Keyword must be text", keyword=5)

    # Technique: statement coverage - runs the "Keyword cannot be blank" line
    def test_keyword_blank(self):
        self.assert_rejected("Keyword cannot be blank", keyword=" ")

    # Technique: statement coverage - runs the return lines for when there are
    # no filters
    def test_no_filters(self):
        bug = self.add_bug()
        self.assert_found([bug])

    # Technique: statement coverage - runs the last line of read_choices, for a
    # filter that is valid
    def test_status_filter(self):
        bug = self.add_bug(status="Closed")
        self.add_bug()
        self.assert_found([bug], status=["Closed"])

    # Technique: statement coverage - runs 'continue' for a private bug, and
    # both return lines in can_see_bug
    def test_private_bug(self):
        self.add_bug(private=True)
        bug = self.add_bug()
        self.assert_found([bug])

    # Technique: statement coverage - runs both lines in matches_assignee that
    # compare names
    def test_assignee(self):
        nobody = self.add_bug()
        amy = self.add_bug(assignee="amy")
        self.assert_found([nobody], assignee="unassigned")
        self.assert_found([amy], assignee="amy")

    # Technique: statement coverage - runs every line that reads and compares
    # the dates, and the error line in read_date
    def test_dates(self):
        self.assert_rejected("To date is not a valid date", date_to="bad")
        self.add_bug(created_at="2026-01-09T12:00:00")
        bug = self.add_bug()
        self.add_bug(created_at="2026-01-11T12:00:00")
        self.assert_found([bug], date_from="2026-01-10",
                          date_to="2026-01-10")

    # Technique: statement coverage - runs every line in matches_keyword,
    # including 'return False'
    def test_keyword(self):
        bug = self.add_bug()
        self.add_bug()
        self.add_comment(bug, "Timeout")
        self.assert_found([bug], keyword="timeout")


if __name__ == "__main__":
    unittest.main()
