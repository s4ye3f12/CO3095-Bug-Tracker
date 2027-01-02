import unittest

from ji239042056.test.search_bugs_base import SearchBugsBase


class TestSearchBugsConditions(SearchBugsBase):
    """US15 - condition testing tests for search_bugs."""

    # Technique: condition testing - 'user is None' is true, then false
    def test_user_is_none(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found")
        self.user = user
        self.assert_found([])

    # Technique: condition testing - 'not user.active' is true, then false
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")
        self.user.active = True
        self.assert_found([])

    # Technique: condition testing - 'user.locked' is true, then false
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")
        self.user.locked = False
        self.assert_found([])

    # Technique: condition testing - 'user.role not in ROLES' is true, then
    # false
    def test_role_not_allowed(self):
        role = self.user.role
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")
        self.user.role = role
        self.assert_found([])

    # Technique: condition testing - can_see_bug: 'not bug.private' is true,
    # then false with the role check both true and false
    def test_can_see_bug(self):
        bug = self.add_bug()
        self.assert_found([bug])
        bug.private = True
        self.assert_found([])
        self.user.role = "admin"
        self.assert_found([bug])

    # Technique: condition testing - read_choices: 'value is None' is true,
    # then false for one value and a list
    def test_choices_given(self):
        bug = self.add_bug()
        self.add_bug(status="Closed")
        self.assertEqual(len(self.search(status=None)), 2)
        self.assert_found([bug], status="Open")
        self.assert_found([bug], status=["Open"])

    # Technique: condition testing - read_choices: 'not choices' and 'choice
    # not in allowed' are true, then false
    def test_choices_not_valid(self):
        self.assert_rejected("Severity list is empty", severity=[])
        self.assert_rejected("Severity is not valid", severity="huge")
        self.assert_found([], severity="high")

    # Technique: condition testing - 'assignee is not None' is true with the
    # blank check both true and false, then it is false
    def test_assignee_blank(self):
        self.assert_rejected("Assignee cannot be blank", assignee=" ")
        self.assert_found([], assignee="amy")
        self.assert_found([], assignee=None)

    # Technique: condition testing - 'keyword is not None' is false, then true
    # with 'not isinstance(keyword, str)' both true and false
    def test_keyword_not_text(self):
        self.assert_found([], keyword=None)
        self.assert_rejected("Keyword must be text", keyword=5)
        self.assert_found([], keyword="login")

    # Technique: condition testing - 'keyword is not None' is false, then true
    # with the blank check both true and false
    def test_keyword_blank(self):
        self.assert_found([], keyword=None)
        self.assert_rejected("Keyword cannot be blank", keyword=" ")
        self.assert_found([], keyword=" login ")

    # Technique: condition testing - matches_assignee: both 'if' conditions are
    # true, then false
    def test_matches_assignee(self):
        nobody = self.add_bug()
        amy = self.add_bug(assignee="amy")
        self.assert_found([nobody, amy], assignee=None)
        self.assert_found([nobody], assignee="unassigned")
        self.assert_found([amy], assignee="amy")

    # Technique: condition testing - read_date_range: both 'is not None' checks
    # are true and false, and the date has and has not got a time
    def test_dates_given(self):
        bug = self.add_bug()
        self.assert_found([bug])
        self.assert_found([bug], date_from="2026-01-10")
        self.assert_found([], date_from="2026-01-10T13:00:00")
        self.assert_found([bug], date_to="2026-01-10")

    # Technique: condition testing - read_date_range: 'start > end' is true,
    # then false
    def test_dates_wrong_way_round(self):
        bug = self.add_bug()
        self.assert_rejected("From date cannot be after",
                             date_from="2026-01-11", date_to="2026-01-10")
        self.assert_found([bug], date_from="2026-01-10",
                          date_to="2026-01-11")

    # Technique: condition testing - matches_dates: 'created < start' and
    # 'created <= end' are both true and false
    def test_matches_dates(self):
        bug = self.add_bug()
        for date_from, date_to, expected in [
                ("2026-01-11", None, []), ("2026-01-10", None, [bug]),
                (None, "2026-01-09", []), (None, "2026-01-10", [bug])]:
            with self.subTest(date_from=date_from, date_to=date_to):
                self.assert_found(expected, date_from=date_from,
                                  date_to=date_to)

    # Technique: condition testing - matches_keyword: the blank check is true,
    # then false with the text check both true and false
    def test_matches_keyword(self):
        bug = self.add_bug()
        self.assert_found([bug], keyword=None)
        self.assert_found([bug], keyword="LOGIN")
        self.assert_found([], keyword="timeout")

    # Technique: condition testing - each filter in the main 'if' is false in
    # turn while the others are true, then all are true
    def test_each_filter(self):
        bug = self.add_bug(assignee="amy")
        right = {"status": "Open", "severity": "high", "assignee": "amy",
                 "date_to": "2026-01-10", "keyword": "login"}
        wrong = {"status": "Closed", "severity": "low", "assignee": "ben",
                 "date_to": "2026-01-09", "keyword": "timeout"}
        self.assert_found([bug], **right)
        for name, value in wrong.items():
            with self.subTest(name=name):
                self.assert_found([], **dict(right, **{name: value}))


if __name__ == "__main__":
    unittest.main()
