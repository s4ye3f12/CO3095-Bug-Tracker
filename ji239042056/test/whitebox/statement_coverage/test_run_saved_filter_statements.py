import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase


class TestRunSavedFilterStatements(SavedFiltersBase):
    """US36 - statement coverage tests for run_saved_filter."""

    # Technique: statement coverage - runs the "User not found" line
    def test_user_not_found(self):
        self.user = None
        self.assert_run_error("User not found")

    # Technique: statement coverage - runs the "account has been deactivated"
    # line
    def test_user_deactivated(self):
        self.user.active = False
        self.assert_run_error("deactivated")

    # Technique: statement coverage - runs the "account is locked" line
    def test_user_locked(self):
        self.user.locked = True
        self.assert_run_error("locked")

    # Technique: statement coverage - runs the "Your role cannot" line
    def test_role_not_allowed(self):
        self.user.role = "guest"
        self.assert_run_error("Your role cannot")

    # Technique: statement coverage - runs the error lines for the name and the
    # bugs
    def test_value_errors(self):
        self.assert_run_error("Filter name is required", "")
        self.bugs = []
        self.assert_run_error("Bugs must be a dictionary")

    # Technique: statement coverage - runs the "no saved filters" and "not
    # found" lines
    def test_filter_not_found(self):
        self.assert_run_error("You have no saved filters")
        self.save()
        self.assert_run_error("Saved filter not found: Other", "Other")

    # Technique: statement coverage - runs the lines that catch an error from
    # check_filters
    def test_damaged_filter(self):
        self.saved = {"jen": {"My filter": {"status": "Done"}}}
        self.assert_run_error("Saved filter My filter is not valid: Status")

    # Technique: statement coverage - runs the line that returns the search
    # results
    def test_filter_run(self):
        bug = self.add_bug()
        self.save()
        self.assertEqual(self.run_filter(), [bug])


if __name__ == "__main__":
    unittest.main()
