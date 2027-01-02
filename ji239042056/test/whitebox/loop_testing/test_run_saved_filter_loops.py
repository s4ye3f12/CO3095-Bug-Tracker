import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase


# n is 20 for the names because of MAX_SAVED_FILTERS. There is no maximum
# number of bugs, so n = 5 is used.
class TestRunSavedFilterLoops(SavedFiltersBase):
    """US36 - loop testing tests for run_saved_filter."""

    def check_names(self, count):
        # the filters are put in directly because 21 could not be saved
        bug = self.add_bug()
        self.saved["jen"] = {"Filter " + str(number): {"status": "Closed"}
                             for number in range(count)}
        self.saved["jen"]["Filter " + str(count - 1)] = {"status": "Open"}
        self.assertEqual(self.run_filter("filter " + str(count - 1)), [bug])
        self.assert_run_error("Saved filter not found", "Other")

    def check_bugs(self, count):
        self.save()
        bugs = [self.add_bug() for _ in range(count)]
        self.assertEqual(self.run_filter(), bugs)

    # Technique: loop testing - saved names loop, skipped because there are no
    # filters
    def test_names_skip(self):
        self.assert_run_error("You have no saved filters")

    # Technique: loop testing - saved names loop, 1 iteration
    def test_names_one(self):
        self.check_names(1)

    # Technique: loop testing - saved names loop, 2 iterations
    def test_names_two(self):
        self.check_names(2)

    # Technique: loop testing - saved names loop, n - 1 = 19 iterations
    def test_names_n_minus_1(self):
        self.check_names(19)

    # Technique: loop testing - saved names loop, n = 20 iterations
    def test_names_n(self):
        self.check_names(20)

    # Technique: loop testing - saved names loop, n + 1 = 21 iterations
    def test_names_n_plus_1(self):
        self.check_names(21)

    # Technique: loop testing - bugs loop, skipped
    def test_bugs_skip(self):
        self.check_bugs(0)

    # Technique: loop testing - bugs loop, 1 iteration
    def test_bugs_one(self):
        self.check_bugs(1)

    # Technique: loop testing - bugs loop, 2 iterations
    def test_bugs_two(self):
        self.check_bugs(2)

    # Technique: loop testing - bugs loop, n - 1 = 4 iterations
    def test_bugs_n_minus_1(self):
        self.check_bugs(4)

    # Technique: loop testing - bugs loop, n = 5 iterations
    def test_bugs_n(self):
        self.check_bugs(5)

    # Technique: loop testing - bugs loop, n + 1 = 6 iterations
    def test_bugs_n_plus_1(self):
        self.check_bugs(6)


if __name__ == "__main__":
    unittest.main()
