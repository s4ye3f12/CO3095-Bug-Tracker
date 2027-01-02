import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.saved_filters_base import SavedFiltersBase


class TestSavedFiltersBranches(SavedFiltersBase):
    """US36 - branch coverage tests for the saved filter functions."""

    def check(self, filters):
        return BugWorkflow.check_filters(self.user, filters)

    def assert_check_error(self, message, filters):
        with self.assertRaisesRegex(ValueError, message):
            self.check(filters)

    # Technique: branch coverage - 'user is None' is true in both functions
    def test_user_is_none(self):
        self.user = None
        self.assert_save_error("User not found")
        self.assert_run_error("User not found")

    # Technique: branch coverage - 'not user.active' is true in both functions
    def test_user_not_active(self):
        self.user.active = False
        self.assert_save_error("deactivated")
        self.assert_run_error("deactivated")

    # Technique: branch coverage - 'user.locked' is true in both functions
    def test_user_locked(self):
        self.user.locked = True
        self.assert_save_error("locked")
        self.assert_run_error("locked")

    # Technique: branch coverage - ROLES check is true in both functions
    def test_role_not_allowed(self):
        self.user.role = "guest"
        self.assert_save_error("Your role cannot save")
        self.assert_run_error("Your role cannot run")

    # Technique: branch coverage - each name check in save_search_filter is
    # true
    def test_save_name_checks(self):
        self.assert_save_error("Filter name is required", " ")
        self.assert_save_error("characters or fewer", "a" * 51)
        self.assert_save_error("can only have", "bad!")

    # Technique: branch coverage - 'existing is not None' is false, then true
    # with 'not overwrite' both true and false
    def test_existing_name(self):
        self.save("Test")
        self.assert_save_error("already have", "Test")
        self.save("Test", {"status": "Closed"}, overwrite=True)
        self.assertEqual(self.saved["jen"], {"Test": {"status": "Closed"}})

    # Technique: branch coverage - MAX_SAVED_FILTERS check is true
    def test_too_many_filters(self):
        for number in range(20):
            self.save(str(number))
        self.assert_save_error("You can only save", "20")

    # Technique: branch coverage - each error in check_filters
    def test_check_filters_errors(self):
        self.assert_check_error("must be a dictionary", None)
        self.assert_check_error("Filter is not valid", {"bad": "x"})
        self.assert_check_error("Assignee must be text", {"assignee": 1})
        self.assert_check_error("Keyword must be text", {"keyword": 1})
        self.assert_check_error("Keyword cannot be blank", {"keyword": " "})
        self.assert_check_error("Status is not valid", {"status": "bad"})
        self.assert_check_error("At least one filter", {})

    # Technique: branch coverage - 'value is None' in check_filters is true,
    # and then the value is saved
    def test_check_filters_skips_empty_values(self):
        self.assertEqual(self.check({"status": None, "keyword": None,
                                     "severity": "low"}),
                         {"severity": "low"})
        self.assertEqual(self.check({"keyword": "login"}),
                         {"keyword": "login"})

    # Technique: branch coverage - the loop in find_filter_name runs 0 times,
    # then the check inside it is false and true
    def test_find_filter_name(self):
        self.assertIsNone(BugWorkflow.find_filter_name({}, "b"))
        own_filters = {"A": {}, "B": {}}
        self.assertEqual(BugWorkflow.find_filter_name(own_filters, "b"), "B")
        self.assertIsNone(BugWorkflow.find_filter_name(own_filters, "c"))

    # Technique: branch coverage - each of the other checks in
    # run_saved_filter is true
    def test_run_checks(self):
        self.assert_run_error("Filter name is required", "")
        self.assert_run_error("You have no saved filters")
        self.save()
        self.assert_run_error("Saved filter not found", "Other")
        self.bugs = []
        self.assert_run_error("Bugs must be a dictionary")

    # Technique: branch coverage - the except branch in run_saved_filter
    def test_run_damaged_filter(self):
        self.saved = {"jen": {"Test": {}}}
        self.assert_run_error("Saved filter Test is not valid", "Test")

    # Technique: branch coverage - every check in run_saved_filter is false
    def test_run_valid_filter(self):
        bug = self.add_bug()
        self.save()
        self.assertEqual(self.run_filter(), [bug])


if __name__ == "__main__":
    unittest.main()
