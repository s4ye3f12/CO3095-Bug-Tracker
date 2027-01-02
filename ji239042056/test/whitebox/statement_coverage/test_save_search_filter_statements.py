import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase


class TestSaveSearchFilterStatements(SavedFiltersBase):
    """US36 - statement coverage tests for save_search_filter."""

    # Technique: statement coverage - runs the "User not found" line
    def test_user_not_found(self):
        self.user = None
        self.assert_save_error("User not found")

    # Technique: statement coverage - runs the "account has been deactivated"
    # line
    def test_user_deactivated(self):
        self.user.active = False
        self.assert_save_error("deactivated")

    # Technique: statement coverage - runs the "account is locked" line
    def test_user_locked(self):
        self.user.locked = True
        self.assert_save_error("locked")

    # Technique: statement coverage - runs the "Your role cannot" line
    def test_role_not_allowed(self):
        self.user.role = "guest"
        self.assert_save_error("Your role cannot")

    # Technique: statement coverage - runs the error line for each name that is
    # not valid
    def test_name_errors(self):
        self.assert_save_error("Filter name is required", "")
        self.assert_save_error("50 characters or fewer", "a" * 51)
        self.assert_save_error("can only have", "Mine!")

    # Technique: statement coverage - runs each error line in check_filters
    def test_filter_errors(self):
        for filters, message in [([], "must be a dictionary"),
                                 ({"title": "a"}, "Filter is not valid"),
                                 ({"keyword": 1}, "Keyword must be text"),
                                 ({"keyword": ""},
                                  "Keyword cannot be blank"),
                                 ({"status": None}, "At least one filter")]:
            with self.subTest(message=message):
                self.assert_save_error(message, filters=filters)

    # Technique: statement coverage - runs the 'continue' line in
    # check_filters and the line that copies a value
    def test_empty_values_not_saved(self):
        self.assertEqual(self.save(filters={"status": None, "keyword": None,
                                            "severity": "low"}),
                         {"severity": "low"})

    # Technique: statement coverage - runs the "already have" line, then the
    # line that deletes the old filter
    def test_name_used(self):
        self.save("Mine")
        self.assert_save_error("already have", "MINE")
        self.save("MINE", overwrite=True)
        self.assertEqual(self.saved, {"jen": {"MINE": {"status": "Open"}}})

    # Technique: statement coverage - runs the "You can only save" line
    def test_limit(self):
        for number in range(20):
            self.save(str(number))
        self.assert_save_error("You can only save 20 filters")


if __name__ == "__main__":
    unittest.main()
