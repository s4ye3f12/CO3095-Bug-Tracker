import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase
from source.models import User

MAX_LENGTH = 50
MAX_FILTERS = 20


class TestSavedFiltersBoundaries(SavedFiltersBase):
    """US36 - boundary value analysis tests for the saved filters."""

    def save_many(self, count):
        for number in range(1, count + 1):
            self.save("Filter " + str(number))

    # Technique: boundary value analysis - names of 0, 1 and 2 characters
    def test_shortest_names(self):
        self.assert_save_error("Filter name is required", "")
        self.save("a")
        self.save("ab")
        self.assertEqual(list(self.saved["jen"]), ["a", "ab"])

    # Technique: boundary value analysis - one below, on and one above the
    # longest name
    def test_longest_names(self):
        for length in [MAX_LENGTH - 1, MAX_LENGTH]:
            with self.subTest(length=length):
                self.save("a" * length)
                self.assertIn("a" * length, self.saved["jen"])
        self.assert_save_error("50 characters or fewer",
                               "a" * (MAX_LENGTH + 1))

    # Technique: boundary value analysis - spaces at the ends do not count
    # towards the length
    def test_length_after_trimming(self):
        self.save("  " + "a" * MAX_LENGTH + "  ")
        self.assertEqual(list(self.saved["jen"]), ["a" * MAX_LENGTH])

    # Technique: boundary value analysis - one below, on and one above the
    # most filters for one user
    def test_number_of_filters(self):
        self.save_many(MAX_FILTERS - 1)
        self.save("Last one")
        self.assertEqual(len(self.saved["jen"]), MAX_FILTERS)
        self.assert_save_error("You can only save 20 filters", "Too many")

    # Technique: boundary value analysis - a filter can be replaced when the
    # user is on the limit, but not added by using overwrite
    def test_overwrite_on_the_limit(self):
        self.save_many(MAX_FILTERS)
        self.save("Filter 1", {"status": "Closed"}, overwrite=True)
        self.assertEqual(len(self.saved["jen"]), MAX_FILTERS)
        self.assertEqual(self.saved["jen"]["Filter 1"], {"status": "Closed"})
        self.assert_save_error("You can only save 20 filters", "New one",
                               overwrite=True)

    # Technique: boundary value analysis - the limit is for each user, so
    # another user still has all of theirs
    def test_limit_for_each_user(self):
        self.save_many(MAX_FILTERS)
        self.user = User("sam", "hash", "tester")
        self.save_many(MAX_FILTERS)
        self.assertEqual(len(self.saved["sam"]), MAX_FILTERS)

    # Technique: boundary value analysis - from date one day before, on and one
    # day after the to date
    def test_date_order(self):
        for date_from in ["2026-01-09", "2026-01-10"]:
            with self.subTest(date_from=date_from):
                filters = {"date_from": date_from, "date_to": "2026-01-10"}
                self.assertEqual(self.save(date_from, filters), filters)
        self.assert_save_error("From date cannot be after",
                               filters={"date_from": "2026-01-11",
                                        "date_to": "2026-01-10"})

    # Technique: boundary value analysis - low, mid-range and high name
    # lengths inside the limits 1 to 50
    def test_name_low_mid_range_and_high(self):
        for length in [5, 25, 45]:
            with self.subTest(length=length):
                self.save("a" * length)
                self.assertIn("a" * length, self.saved["jen"])

    # Technique: boundary value analysis - low, mid-range and high numbers of
    # filters inside the limits 0 to 20
    def test_filters_low_mid_range_and_high(self):
        for count in [3, 10, 17]:
            with self.subTest(count=count):
                self.setUp()
                self.save_many(count)
                self.assertEqual(len(self.saved["jen"]), count)


if __name__ == "__main__":
    unittest.main()
