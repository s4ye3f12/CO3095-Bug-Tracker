import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase

EVERY_FILTER = {"status": "Open", "severity": "high", "assignee": "amy",
                "date_from": "2026-01-01", "date_to": "2026-01-31",
                "keyword": "login"}


# n is 6 for the filters because there are 6 in FILTER_KEYS, and 20 for the
# names because of MAX_SAVED_FILTERS. The loop that checks the assignee and
# keyword always runs twice.
class TestSaveSearchFilterLoops(SavedFiltersBase):
    """US36 - loop testing tests for save_search_filter."""

    def check_keys(self, count):
        filters = dict(list(EVERY_FILTER.items())[:count])
        self.assertEqual(self.save(filters=filters), filters)

    def check_names(self, count):
        # the filters are put in directly because 21 could not be saved
        names = ["Filter " + str(number) for number in range(count)]
        self.saved["jen"] = {name: {"status": "Open"} for name in names}
        if count >= 20:
            self.assert_save_error("only save 20 filters", "New")
        else:
            self.save("New")
            self.assertEqual(list(self.saved["jen"]), names + ["New"])
        if count:
            self.assert_save_error("already have", names[-1])

    # Technique: loop testing - filters loops in check_filters, skipped because
    # a filter is needed
    def test_keys_skip(self):
        self.assert_save_error("At least one filter", filters={})

    # Technique: loop testing - filters loops in check_filters, 1 iteration
    def test_keys_one(self):
        self.check_keys(1)

    # Technique: loop testing - filters loops in check_filters, 2 iterations
    def test_keys_two(self):
        self.check_keys(2)

    # Technique: loop testing - filters loops in check_filters, n - 1 = 5
    # iterations
    def test_keys_n_minus_1(self):
        self.check_keys(5)

    # Technique: loop testing - filters loops in check_filters, n = 6
    # iterations
    def test_keys_n(self):
        self.check_keys(6)

    # Technique: loop testing - filters loop in check_filters, n + 1 = 7
    # iterations, where the seventh is an error because there are only 6
    # filters
    def test_keys_n_plus_1(self):
        filters = dict(EVERY_FILTER, title="Login")
        self.assert_save_error("Filter is not valid: title", filters=filters)

    # Technique: loop testing - saved names loop in find_filter_name, skipped
    def test_names_skip(self):
        self.check_names(0)

    # Technique: loop testing - saved names loop in find_filter_name, 1
    # iteration
    def test_names_one(self):
        self.check_names(1)

    # Technique: loop testing - saved names loop in find_filter_name, 2
    # iterations
    def test_names_two(self):
        self.check_names(2)

    # Technique: loop testing - saved names loop in find_filter_name, n - 1 =
    # 19 iterations
    def test_names_n_minus_1(self):
        self.check_names(19)

    # Technique: loop testing - saved names loop in find_filter_name, n = 20
    # iterations
    def test_names_n(self):
        self.check_names(20)

    # Technique: loop testing - saved names loop in find_filter_name, n + 1 =
    # 21 iterations
    def test_names_n_plus_1(self):
        self.check_names(21)


if __name__ == "__main__":
    unittest.main()
