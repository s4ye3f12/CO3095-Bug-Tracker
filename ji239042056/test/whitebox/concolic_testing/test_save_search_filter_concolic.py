# US36 - Save search filters, save_search_filter
# White-box technique: Concolic Testing

import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase


# The short names, such as USER_OK, are explained in
# symbolic_execution/save_search_filter_paths.txt
class TestSaveSearchFilterConcolic(SavedFiltersBase):

    # Run 1: starting input, a new filter for Open bugs, path constraint:
    # USER_OK AND not is_blank(name) AND len(name) <= MAX_FILTER_NAME_LENGTH
    # AND re.fullmatch(FILTER_NAME_PATTERN, name) AND check_filters(user) works
    # AND not (existing is not None and (not overwrite)) AND not (existing is
    # None and len(own_filters) >= MAX_SAVED_FILTERS) AND existing is None
    def test_run_1(self):
        self.assertEqual(self.save("Bugs to do"), {"status": "Open"})
        self.assertEqual(self.saved,
                         {"jen": {"Bugs to do": {"status": "Open"}}})

    # Run 2: flips "existing is None" from run 1, new path constraint: USER_OK
    # AND not is_blank(name) AND len(name) <= MAX_FILTER_NAME_LENGTH AND
    # re.fullmatch(FILTER_NAME_PATTERN, name) AND check_filters(user) works AND
    # not (existing is not None and (not overwrite)) AND not (existing is None
    # and len(own_filters) >= MAX_SAVED_FILTERS) AND existing is not None
    def test_run_2(self):
        self.save("Bugs to do")
        self.save("bugs to do", {"assignee": "amy"}, overwrite=True)
        self.assertEqual(self.saved,
                         {"jen": {"bugs to do": {"assignee": "amy"}}})

    # Run 3: flips "not (existing is None and len(own_filters) >=
    # MAX_SAVED_FILTERS)" from run 1, new path constraint: USER_OK AND not
    # is_blank(name) AND len(name) <= MAX_FILTER_NAME_LENGTH AND
    # re.fullmatch(FILTER_NAME_PATTERN, name) AND check_filters(user) works AND
    # not (existing is not None and (not overwrite)) AND (existing is None and
    # len(own_filters) >= MAX_SAVED_FILTERS)
    def test_run_3(self):
        for number in range(20):
            self.save(str(number))
        self.assert_save_error("only save 20 filters", "Bugs to do")

    # Run 4: flips "not (existing is not None and (not overwrite))" from run 1,
    # new path constraint: USER_OK AND not is_blank(name) AND len(name) <=
    # MAX_FILTER_NAME_LENGTH AND re.fullmatch(FILTER_NAME_PATTERN, name) AND
    # check_filters(user) works AND (existing is not None and (not overwrite))
    def test_run_4(self):
        self.save("Bugs to do")
        self.assert_save_error("already have a filter", "bugs to do")

    # Run 5: flips "check_filters(user) works" from run 1, new path constraint:
    # USER_OK AND not is_blank(name) AND len(name) <= MAX_FILTER_NAME_LENGTH
    # AND re.fullmatch(FILTER_NAME_PATTERN, name) AND check_filters(user)
    # raises
    def test_run_5(self):
        self.assert_save_error("Keyword cannot be blank",
                               filters={"keyword": " "})

    # Run 6: flips "re.fullmatch(FILTER_NAME_PATTERN, name)" from run 1, new
    # path constraint: USER_OK AND not is_blank(name) AND len(name) <=
    # MAX_FILTER_NAME_LENGTH AND not re.fullmatch(FILTER_NAME_PATTERN, name)
    def test_run_6(self):
        self.assert_save_error("can only have", "a/b")

    # Run 7: flips "len(name) <= MAX_FILTER_NAME_LENGTH" from run 1, new path
    # constraint: USER_OK AND not is_blank(name) AND len(name) >
    # MAX_FILTER_NAME_LENGTH
    def test_run_7(self):
        self.assert_save_error("50 characters or fewer", "b" * 80)

    # Run 8: flips "not is_blank(name)" from run 1, new path constraint:
    # USER_OK AND is_blank(name)
    def test_run_8(self):
        self.assert_save_error("Filter name is required", "")

    # Run 9: flips "user.role in ROLES" from run 1, new path constraint: user
    # is not None AND user.active AND not user.locked AND user.role not in
    # ROLES
    def test_run_9(self):
        self.user.role = "guest"
        self.assert_save_error("Your role cannot")

    # Run 10: flips "not user.locked" from run 1, new path constraint: user is
    # not None AND user.active AND user.locked
    def test_run_10(self):
        self.user.locked = True
        self.assert_save_error("locked")

    # Run 11: flips "user.active" from run 1, new path constraint: user is not
    # None AND not user.active
    def test_run_11(self):
        self.user.active = False
        self.assert_save_error("deactivated")

    # Run 12: flips "user is not None" from run 1, new path constraint: user is
    # None
    def test_run_12(self):
        self.user = None
        self.assert_save_error("User not found")


if __name__ == "__main__":
    unittest.main()
