import unittest

from ji239042056.test.search_bugs_base import SearchBugsBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestSearchBugsMutation(SearchBugsBase):
    """US15 - mutation testing tests for search_bugs."""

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
        self.assert_found([])

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the role
    # check
    def test_role_check(self):
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")

    # Technique: mutation testing - ROR, 'created < start' changed to '<=' and
    # 'created <= end' changed to '<'
    def test_date_limits(self):
        bug = self.add_bug()
        time = "2026-01-10T12:00:00"
        self.assert_found([bug], date_from=time, date_to=time)
        self.assert_found([], date_from="2026-01-10T12:00:01")
        self.assert_found([], date_to="2026-01-10T11:59:59")

    # Technique: mutation testing - ROR, 'created < start' changed to '==' or
    # '>', and 'created <= end' changed to '==' or '>='
    def test_inside_dates(self):
        bug = self.add_bug()
        self.assert_found([bug], date_from="2026-01-01")
        self.assert_found([bug], date_to="2026-01-20")
        self.assert_found([bug], date_from="2026-01-01", date_to="2026-01-20")
        self.assert_found([], date_from="2026-01-20")

    # Technique: mutation testing - ROR, 'start > end' changed to '>=', '<' or
    # '==', and COR, 'and' changed to 'or' in the same check
    def test_date_order(self):
        time = "2026-01-10T12:00:00"
        self.assert_found([], date_from=time, date_to=time)
        self.assert_rejected("From date cannot be after", date_from=time,
                             date_to="2026-01-10T11:59:59")
        self.assert_found([], date_from="2026-01-01", date_to="2026-01-20")

    # Technique: mutation testing - ROR, 'len(date_from) == 10' changed to
    # '!=', and UOI, the hour, minute or second changed from 0
    def test_start_of_day(self):
        bug = self.add_bug(created_at="2026-01-10T00:00:00")
        self.assert_found([bug], date_from="2026-01-10")
        self.assert_found([], date_from="2026-01-10T00:00:01")
        self.add_bug(created_at="2026-01-09T23:59:59")
        self.assert_found([bug], date_from="2026-01-10")

    # Technique: mutation testing - COR, each 'and' in the main check changed
    # to 'or', so one wrong filter is ignored
    def test_every_filter_needed(self):
        self.add_bug(assignee="amy")
        right = {"status": "Open", "severity": "high", "assignee": "amy",
                 "date_to": "2026-01-10", "keyword": "login"}
        for name, value in [("status", "Closed"), ("severity", "low"),
                            ("assignee", "ben"), ("date_to", "2026-01-09"),
                            ("keyword", "timeout")]:
            with self.subTest(name=name):
                self.assert_found([], **dict(right, **{name: value}))

    # Technique: mutation testing - COR, 'or' changed to 'and' or a 'not'
    # removed in can_see_bug, and ROR, 'in' changed to 'not in'
    def test_private_bugs(self):
        self.add_bug(private=True)
        reported = self.add_bug(private=True, reporter="jen")
        public = self.add_bug()
        self.assert_found([reported, public])
        self.user.role = "admin"
        self.assertEqual(len(self.search()), 3)

    # Technique: mutation testing - COR, 'or' changed to 'and' in
    # matches_choices, and ROR, 'in' changed to 'not in'
    def test_choices(self):
        bug = self.add_bug()
        other = self.add_bug(status="Closed")
        self.assert_found([bug, other])
        self.assert_found([other], status="Closed")

    # Technique: mutation testing - COR, the 'not' removed from 'not choices',
    # and ROR, 'not in allowed' changed to 'in'
    def test_choices_not_valid(self):
        self.assert_rejected("Status list is empty", status=[])
        self.assert_rejected("Status is not valid", status=["Open", "Done"])
        self.assert_rejected("Severity is not valid", severity="huge")

    # Technique: mutation testing - ROR, '==' changed to '!=' and 'is None'
    # changed to 'is not None' for the assignee, and COR, 'and' changed to 'or'
    def test_assignee(self):
        nobody = self.add_bug()
        amy = self.add_bug(assignee="Amy")
        self.assert_found([nobody, amy])
        self.assert_found([nobody], assignee="Unassigned")
        self.assert_found([amy], assignee="amy")
        self.assert_rejected("Assignee cannot be blank", assignee="")

    # Technique: mutation testing - COR, 'and' changed to 'or' or the 'not'
    # removed in the keyword text check, and ROR, 'is not None' changed to 'is
    # None'
    def test_keyword_not_text(self):
        self.assert_rejected("Keyword must be text", keyword=5)
        self.assert_found([], keyword="login")
        self.assert_found([], keyword=None)

    # Technique: mutation testing - COR, 'and' changed to 'or' or a 'not' added
    # in the blank keyword check, and ROR, 'is not None' changed to 'is None'
    def test_keyword_blank(self):
        self.assert_rejected("Keyword cannot be blank", keyword=" ")
        self.assert_found([], keyword="login")
        self.assert_found([], keyword=None)

    # Technique: mutation testing - ROR, 'keyword in text' changed to 'not in',
    # and COR, a 'not' added to the blank check
    def test_keyword(self):
        bug = self.add_bug()
        self.assert_found([bug], keyword=None)
        self.assert_found([bug], keyword=" LOGIN ")
        self.assert_found([], keyword="timeout")

    # Technique: mutation testing - ABS, the length used to sort the IDs made
    # negative or 0, or reverse=True changed to False
    def test_order(self):
        self.add_bug(status="Closed")
        second = self.add_bug()
        for _ in range(7):
            self.add_bug(status="Closed")
        tenth = self.add_bug()
        newer = self.add_bug(created_at="2026-01-11T12:00:00")
        self.bugs = dict(reversed(self.bugs.items()))
        self.assert_found([newer, second, tenth], status="Open")


if __name__ == "__main__":
    unittest.main()
