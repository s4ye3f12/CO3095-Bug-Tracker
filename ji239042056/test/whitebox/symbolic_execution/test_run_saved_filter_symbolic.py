# US36 - Save search filters, run_saved_filter
# White-box technique: Symbolic Execution

import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase


# The path tree and the meaning of the short names, such as USER_OK, are in
# run_saved_filter_paths.txt
class TestRunSavedFilterSymbolic(SavedFiltersBase):

    # Path 1: user is None
    def test_path_1(self):
        self.user = None
        self.assert_run_error("User not found")

    # Path 2: user is not None AND not user.active
    def test_path_2(self):
        self.user.active = False
        self.assert_run_error("deactivated")

    # Path 3: user is not None AND user.active AND user.locked
    def test_path_3(self):
        self.user.locked = True
        self.assert_run_error("locked")

    # Path 4: user is not None AND user.active AND not user.locked AND
    # user.role not in ROLES
    def test_path_4(self):
        self.user.role = "guest"
        self.assert_run_error("Your role cannot")

    # Path 5: USER_OK AND is_blank(name)
    def test_path_5(self):
        self.assert_run_error("Filter name is required", " ")

    # Path 6: USER_OK AND not is_blank(name) AND not isinstance(bugs, dict)
    def test_path_6(self):
        self.bugs = []
        self.assert_run_error("Bugs must be a dictionary")

    # Path 7: USER_OK AND not is_blank(name) AND isinstance(bugs, dict) AND not
    # own_filters
    def test_path_7(self):
        self.assert_run_error("You have no saved filters")

    # Path 8: USER_OK AND not is_blank(name) AND isinstance(bugs, dict) AND
    # own_filters AND saved_name is None
    def test_path_8(self):
        self.save()
        self.assert_run_error("Saved filter not found: Other", "Other")

    # Path 9: USER_OK AND not is_blank(name) AND isinstance(bugs, dict) AND
    # own_filters AND saved_name is not None AND check_filters(user) raises
    def test_path_9(self):
        self.saved = {"jen": {"My filter": {"status": "Finished"}}}
        self.assert_run_error("Saved filter My filter is not valid")

    # Path 10: USER_OK AND not is_blank(name) AND isinstance(bugs, dict) AND
    # own_filters AND saved_name is not None AND check_filters(user) works AND
    # search_bugs(bugs) raises
    def test_path_10(self):
        self.save(filters={"date_from": "2026-01-01"})
        self.add_bug(created_at="bad")
        self.assert_run_error("Created date is not a valid date")

    # Path 11: USER_OK AND not is_blank(name) AND isinstance(bugs, dict) AND
    # own_filters AND saved_name is not None AND check_filters(user) works AND
    # search_bugs(bugs) works
    def test_path_11(self):
        self.save()
        bug = self.add_bug()
        self.add_bug(status="Closed")
        self.assertEqual(self.run_filter(), [bug])


if __name__ == "__main__":
    unittest.main()
