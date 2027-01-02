# US36 - Save search filters, run_saved_filter
# White-box technique: Concolic Testing

import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase


# The short names, such as USER_OK, are explained in
# symbolic_execution/run_saved_filter_paths.txt
class TestRunSavedFilterConcolic(SavedFiltersBase):

    # Run 1: starting input, a saved filter for Open bugs, with one Open and
    # one Closed bug, path constraint: USER_OK AND not is_blank(name) AND
    # isinstance(bugs, dict) AND own_filters AND saved_name is not None AND
    # check_filters(user) works AND search_bugs(bugs) works
    def test_run_1(self):
        self.save()
        bug = self.add_bug()
        self.add_bug(status="Closed")
        self.assertEqual(self.run_filter("MY FILTER"), [bug])

    # Run 2: flips "search_bugs(bugs) works" from run 1, new path constraint:
    # USER_OK AND not is_blank(name) AND isinstance(bugs, dict) AND own_filters
    # AND saved_name is not None AND check_filters(user) works AND
    # search_bugs(bugs) raises
    def test_run_2(self):
        self.save(filters={"date_to": "2026-01-31"})
        self.add_bug(created_at="2026-01-32")
        self.assert_run_error("Created date is not a valid date")

    # Run 3: flips "check_filters(user) works" from run 1, new path constraint:
    # USER_OK AND not is_blank(name) AND isinstance(bugs, dict) AND own_filters
    # AND saved_name is not None AND check_filters(user) raises
    def test_run_3(self):
        self.saved = {"jen": {"My filter": {}}}
        self.assert_run_error("Saved filter My filter is not valid")

    # Run 4: flips "saved_name is not None" from run 1, new path constraint:
    # USER_OK AND not is_blank(name) AND isinstance(bugs, dict) AND own_filters
    # AND saved_name is None
    def test_run_4(self):
        self.save()
        self.assert_run_error("Saved filter not found: Login bugs",
                              "Login bugs")

    # Run 5: flips "own_filters" from run 1, new path constraint: USER_OK AND
    # not is_blank(name) AND isinstance(bugs, dict) AND not own_filters
    def test_run_5(self):
        self.assert_run_error("You have no saved filters")

    # Run 6: flips "isinstance(bugs, dict)" from run 1, new path constraint:
    # USER_OK AND not is_blank(name) AND not isinstance(bugs, dict)
    def test_run_6(self):
        self.bugs = None
        self.assert_run_error("Bugs must be a dictionary")

    # Run 7: flips "not is_blank(name)" from run 1, new path constraint:
    # USER_OK AND is_blank(name)
    def test_run_7(self):
        self.assert_run_error("Filter name is required", "")

    # Run 8: flips "user.role in ROLES" from run 1, new path constraint: user
    # is not None AND user.active AND not user.locked AND user.role not in
    # ROLES
    def test_run_8(self):
        self.user.role = "guest"
        self.assert_run_error("Your role cannot")

    # Run 9: flips "not user.locked" from run 1, new path constraint: user is
    # not None AND user.active AND user.locked
    def test_run_9(self):
        self.user.locked = True
        self.assert_run_error("locked")

    # Run 10: flips "user.active" from run 1, new path constraint: user is not
    # None AND not user.active
    def test_run_10(self):
        self.user.active = False
        self.assert_run_error("deactivated")

    # Run 11: flips "user is not None" from run 1, new path constraint: user is
    # None
    def test_run_11(self):
        self.user = None
        self.assert_run_error("User not found")


if __name__ == "__main__":
    unittest.main()
