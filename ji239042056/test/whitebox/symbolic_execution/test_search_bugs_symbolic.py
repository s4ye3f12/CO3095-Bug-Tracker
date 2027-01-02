# US15 - Search and filter bugs, search_bugs
# White-box technique: Symbolic Execution

import unittest

from ji239042056.test.search_bugs_base import SearchBugsBase


# The path tree and the meaning of the short names, such as USER_OK, are in
# search_bugs_paths.txt
class TestSearchBugsSymbolic(SearchBugsBase):

    # Path 1: user is None
    def test_path_1(self):
        self.user = None
        self.assert_rejected("User not found")

    # Path 2: user is not None AND not user.active
    def test_path_2(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Path 3: user is not None AND user.active AND user.locked
    def test_path_3(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Path 4: user is not None AND user.active AND not user.locked AND
    # user.role not in ROLES
    def test_path_4(self):
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")

    # Path 5: USER_OK AND read_choices(status) raises
    def test_path_5(self):
        self.assert_rejected("Status is not valid", status="Finished")

    # Path 6: USER_OK AND read_choices(status) works AND read_choices(severity)
    # raises
    def test_path_6(self):
        self.assert_rejected("Severity is not valid", severity="huge")

    # Path 7: USER_OK AND read_choices(status) works AND read_choices(severity)
    # works AND (assignee is not None and is_blank(assignee))
    def test_path_7(self):
        self.assert_rejected("Assignee cannot be blank", assignee=" ")

    # Path 8: USER_OK AND read_choices(status) works AND read_choices(severity)
    # works AND not (assignee is not None and is_blank(assignee)) AND (keyword
    # is not None and (not isinstance(keyword, str)))
    def test_path_8(self):
        self.assert_rejected("Keyword must be text", keyword=5)

    # Path 9: USER_OK AND read_choices(status) works AND read_choices(severity)
    # works AND not (assignee is not None and is_blank(assignee)) AND not
    # (keyword is not None and (not isinstance(keyword, str))) AND (keyword is
    # not None and is_blank(keyword))
    def test_path_9(self):
        self.assert_rejected("Keyword cannot be blank", keyword=" ")

    # Path 10: USER_OK AND read_choices(status) works AND
    # read_choices(severity) works AND not (assignee is not None and
    # is_blank(assignee)) AND not (keyword is not None and (not
    # isinstance(keyword, str))) AND not (keyword is not None and
    # is_blank(keyword)) AND read_date_range(date_from) raises
    def test_path_10(self):
        self.assert_rejected("From date is not a valid date",
                             date_from="today")

    # Path 11: USER_OK AND read_choices(status) works AND
    # read_choices(severity) works AND not (assignee is not None and
    # is_blank(assignee)) AND not (keyword is not None and (not
    # isinstance(keyword, str))) AND not (keyword is not None and
    # is_blank(keyword)) AND read_date_range(date_from) works AND for bug in
    # bugs.values() runs 0 times
    def test_path_11(self):
        self.assert_found([])

    # Path 12: USER_OK AND read_choices(status) works AND
    # read_choices(severity) works AND not (assignee is not None and
    # is_blank(assignee)) AND not (keyword is not None and (not
    # isinstance(keyword, str))) AND not (keyword is not None and
    # is_blank(keyword)) AND read_date_range(date_from) works AND for bug in
    # bugs.values() runs once AND not can_see_bug(bug, user)
    def test_path_12(self):
        self.add_bug(private=True)
        self.assert_found([])

    # Path 13: USER_OK AND read_choices(status) works AND
    # read_choices(severity) works AND not (assignee is not None and
    # is_blank(assignee)) AND not (keyword is not None and (not
    # isinstance(keyword, str))) AND not (keyword is not None and
    # is_blank(keyword)) AND read_date_range(date_from) works AND for bug in
    # bugs.values() runs once AND can_see_bug(bug, user) AND matches_dates(bug)
    # raises
    def test_path_13(self):
        self.add_bug(created_at="bad")
        self.assert_rejected("Created date is not a valid date",
                             date_from="2026-01-01")

    # Path 14: USER_OK AND read_choices(status) works AND
    # read_choices(severity) works AND not (assignee is not None and
    # is_blank(assignee)) AND not (keyword is not None and (not
    # isinstance(keyword, str))) AND not (keyword is not None and
    # is_blank(keyword)) AND read_date_range(date_from) works AND for bug in
    # bugs.values() runs once AND can_see_bug(bug, user) AND FILTERS_MATCH
    def test_path_14(self):
        bug = self.add_bug()
        self.assert_found([bug], status="Open", keyword="login")

    # Path 15: USER_OK AND read_choices(status) works AND
    # read_choices(severity) works AND not (assignee is not None and
    # is_blank(assignee)) AND not (keyword is not None and (not
    # isinstance(keyword, str))) AND not (keyword is not None and
    # is_blank(keyword)) AND read_date_range(date_from) works AND for bug in
    # bugs.values() runs once AND can_see_bug(bug, user) AND not FILTERS_MATCH
    def test_path_15(self):
        self.add_bug()
        self.assert_found([], status="Closed", keyword="login")


if __name__ == "__main__":
    unittest.main()
