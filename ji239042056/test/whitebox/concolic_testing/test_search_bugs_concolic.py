# US15 - Search and filter bugs, search_bugs
# White-box technique: Concolic Testing

import unittest

from ji239042056.test.search_bugs_base import SearchBugsBase


# The short names, such as USER_OK, are explained in
# symbolic_execution/search_bugs_paths.txt
class TestSearchBugsConcolic(SearchBugsBase):

    # Run 1: starting input, one bug, status ["Open"] and keyword "BUTTON",
    # path constraint: USER_OK AND read_choices(status) works AND
    # read_choices(severity) works AND not (assignee is not None and
    # is_blank(assignee)) AND not (keyword is not None and (not
    # isinstance(keyword, str))) AND not (keyword is not None and
    # is_blank(keyword)) AND read_date_range(date_from) works AND for bug in
    # bugs.values() runs once AND can_see_bug(bug, user) AND FILTERS_MATCH
    def test_run_1(self):
        bug = self.add_bug()
        self.assert_found([bug], status=["Open"], keyword="BUTTON")

    # Run 2: flips "FILTERS_MATCH" from run 1, new path constraint: USER_OK AND
    # read_choices(status) works AND read_choices(severity) works AND not
    # (assignee is not None and is_blank(assignee)) AND not (keyword is not
    # None and (not isinstance(keyword, str))) AND not (keyword is not None and
    # is_blank(keyword)) AND read_date_range(date_from) works AND for bug in
    # bugs.values() runs once AND can_see_bug(bug, user) AND matches_dates(bug)
    # raises
    def test_run_2(self):
        self.add_bug(created_at="2026-01-32")
        self.assert_rejected("Created date is not a valid date",
                             date_from="2026-01-01")

    # Run 3: flips "FILTERS_MATCH" from run 1, new path constraint: USER_OK AND
    # read_choices(status) works AND read_choices(severity) works AND not
    # (assignee is not None and is_blank(assignee)) AND not (keyword is not
    # None and (not isinstance(keyword, str))) AND not (keyword is not None and
    # is_blank(keyword)) AND read_date_range(date_from) works AND for bug in
    # bugs.values() runs once AND can_see_bug(bug, user) AND not FILTERS_MATCH
    def test_run_3(self):
        self.add_bug()
        self.assert_found([], status="Open", keyword="timeout")

    # Run 4: flips "can_see_bug(bug, user)" from run 1, new path constraint:
    # USER_OK AND read_choices(status) works AND read_choices(severity) works
    # AND not (assignee is not None and is_blank(assignee)) AND not (keyword is
    # not None and (not isinstance(keyword, str))) AND not (keyword is not None
    # and is_blank(keyword)) AND read_date_range(date_from) works AND for bug
    # in bugs.values() runs once AND not can_see_bug(bug, user)
    def test_run_4(self):
        self.add_bug(private=True)
        self.assert_found([])

    # Run 5: flips "for bug in bugs.values() runs once" from run 1, new path
    # constraint: USER_OK AND read_choices(status) works AND
    # read_choices(severity) works AND not (assignee is not None and
    # is_blank(assignee)) AND not (keyword is not None and (not
    # isinstance(keyword, str))) AND not (keyword is not None and
    # is_blank(keyword)) AND read_date_range(date_from) works AND for bug in
    # bugs.values() runs 0 times
    def test_run_5(self):
        self.assert_found([])

    # Run 6: flips "read_date_range(date_from) works" from run 1, new path
    # constraint: USER_OK AND read_choices(status) works AND
    # read_choices(severity) works AND not (assignee is not None and
    # is_blank(assignee)) AND not (keyword is not None and (not
    # isinstance(keyword, str))) AND not (keyword is not None and
    # is_blank(keyword)) AND read_date_range(date_from) raises
    def test_run_6(self):
        self.assert_rejected("From date cannot be after",
                             date_from="2026-02-01", date_to="2026-01-01")

    # Run 7: flips "not (keyword is not None and is_blank(keyword))" from run
    # 1, new path constraint: USER_OK AND read_choices(status) works AND
    # read_choices(severity) works AND not (assignee is not None and
    # is_blank(assignee)) AND not (keyword is not None and (not
    # isinstance(keyword, str))) AND (keyword is not None and
    # is_blank(keyword))
    def test_run_7(self):
        self.assert_rejected("Keyword cannot be blank", keyword="")

    # Run 8: flips "not (keyword is not None and (not isinstance(keyword,
    # str)))" from run 1, new path constraint: USER_OK AND read_choices(status)
    # works AND read_choices(severity) works AND not (assignee is not None and
    # is_blank(assignee)) AND (keyword is not None and (not isinstance(keyword,
    # str)))
    def test_run_8(self):
        self.assert_rejected("Keyword must be text", keyword=["login"])

    # Run 9: flips "not (assignee is not None and is_blank(assignee))" from run
    # 1, new path constraint: USER_OK AND read_choices(status) works AND
    # read_choices(severity) works AND (assignee is not None and
    # is_blank(assignee))
    def test_run_9(self):
        self.assert_rejected("Assignee cannot be blank", assignee="")

    # Run 10: flips "read_choices(severity) works" from run 1, new path
    # constraint: USER_OK AND read_choices(status) works AND
    # read_choices(severity) raises
    def test_run_10(self):
        self.assert_rejected("Severity is not valid", severity="urgent")

    # Run 11: flips "read_choices(status) works" from run 1, new path
    # constraint: USER_OK AND read_choices(status) raises
    def test_run_11(self):
        self.assert_rejected("Status list is empty", status=[])

    # Run 12: flips "user.role in ROLES" from run 1, new path constraint: user
    # is not None AND user.active AND not user.locked AND user.role not in
    # ROLES
    def test_run_12(self):
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")

    # Run 13: flips "not user.locked" from run 1, new path constraint: user is
    # not None AND user.active AND user.locked
    def test_run_13(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Run 14: flips "user.active" from run 1, new path constraint: user is not
    # None AND not user.active
    def test_run_14(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Run 15: flips "user is not None" from run 1, new path constraint: user is
    # None
    def test_run_15(self):
        self.user = None
        self.assert_rejected("User not found")


if __name__ == "__main__":
    unittest.main()
