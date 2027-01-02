# US36 - Save search filters, save_search_filter
# White-box technique: Symbolic Execution

import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase


# The path tree and the meaning of the short names, such as USER_OK, are in
# save_search_filter_paths.txt
class TestSaveSearchFilterSymbolic(SavedFiltersBase):

    # Path 1: user is None
    def test_path_1(self):
        self.user = None
        self.assert_save_error("User not found")

    # Path 2: user is not None AND not user.active
    def test_path_2(self):
        self.user.active = False
        self.assert_save_error("deactivated")

    # Path 3: user is not None AND user.active AND user.locked
    def test_path_3(self):
        self.user.locked = True
        self.assert_save_error("locked")

    # Path 4: user is not None AND user.active AND not user.locked AND
    # user.role not in ROLES
    def test_path_4(self):
        self.user.role = "guest"
        self.assert_save_error("Your role cannot")

    # Path 5: USER_OK AND is_blank(name)
    def test_path_5(self):
        self.assert_save_error("Filter name is required", " ")

    # Path 6: USER_OK AND not is_blank(name) AND len(name) >
    # MAX_FILTER_NAME_LENGTH
    def test_path_6(self):
        self.assert_save_error("50 characters or fewer", "a" * 51)

    # Path 7: USER_OK AND not is_blank(name) AND len(name) <=
    # MAX_FILTER_NAME_LENGTH AND not re.fullmatch(FILTER_NAME_PATTERN, name)
    def test_path_7(self):
        self.assert_save_error("can only have", "Mine!")

    # Path 8: USER_OK AND not is_blank(name) AND len(name) <=
    # MAX_FILTER_NAME_LENGTH AND re.fullmatch(FILTER_NAME_PATTERN, name) AND
    # check_filters(user) raises
    def test_path_8(self):
        self.assert_save_error("Status is not valid",
                               filters={"status": "Finished"})

    # Path 9: USER_OK AND not is_blank(name) AND len(name) <=
    # MAX_FILTER_NAME_LENGTH AND re.fullmatch(FILTER_NAME_PATTERN, name) AND
    # check_filters(user) works AND (existing is not None and (not overwrite))
    def test_path_9(self):
        self.save("Mine")
        self.assert_save_error("already have a filter", "MINE")

    # Path 10: USER_OK AND not is_blank(name) AND len(name) <=
    # MAX_FILTER_NAME_LENGTH AND re.fullmatch(FILTER_NAME_PATTERN, name) AND
    # check_filters(user) works AND not (existing is not None and (not
    # overwrite)) AND (existing is None and len(own_filters) >=
    # MAX_SAVED_FILTERS)
    def test_path_10(self):
        for number in range(20):
            self.save(str(number))
        self.assert_save_error("only save 20 filters", "Mine")

    # Path 11: USER_OK AND not is_blank(name) AND len(name) <=
    # MAX_FILTER_NAME_LENGTH AND re.fullmatch(FILTER_NAME_PATTERN, name) AND
    # check_filters(user) works AND not (existing is not None and (not
    # overwrite)) AND not (existing is None and len(own_filters) >=
    # MAX_SAVED_FILTERS) AND existing is not None
    def test_path_11(self):
        self.save("Mine")
        self.save("MINE", {"severity": "low"}, overwrite=True)
        self.assertEqual(self.saved, {"jen": {"MINE": {"severity": "low"}}})

    # Path 12: USER_OK AND not is_blank(name) AND len(name) <=
    # MAX_FILTER_NAME_LENGTH AND re.fullmatch(FILTER_NAME_PATTERN, name) AND
    # check_filters(user) works AND not (existing is not None and (not
    # overwrite)) AND not (existing is None and len(own_filters) >=
    # MAX_SAVED_FILTERS) AND existing is None
    def test_path_12(self):
        self.assertEqual(self.save("Mine"), {"status": "Open"})
        self.assertEqual(self.saved, {"jen": {"Mine": {"status": "Open"}}})


if __name__ == "__main__":
    unittest.main()
