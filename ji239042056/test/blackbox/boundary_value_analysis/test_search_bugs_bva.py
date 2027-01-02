import unittest

from ji239042056.test.search_bugs_base import SearchBugsBase


class TestSearchBugsBoundaries(SearchBugsBase):
    """US15 - boundary value analysis tests for search_bugs."""

    def check_created(self, cases, **filters):
        # each case is when the bug was created and if it should be found
        for created_at, found in cases:
            with self.subTest(created_at=created_at):
                self.setUp()
                bug = self.add_bug(created_at=created_at)
                self.assert_found([bug] if found else [], **filters)

    # Technique: boundary value analysis - around midnight on the from date
    def test_from_date(self):
        self.check_created([("2026-01-09T23:59:59", False),
                            ("2026-01-10T00:00:00", True),
                            ("2026-01-10T00:00:01", True)],
                           date_from="2026-01-10")

    # Technique: boundary value analysis - around the end of the to date
    def test_to_date(self):
        self.check_created([("2026-01-10T23:59:58", True),
                            ("2026-01-10T23:59:59", True),
                            ("2026-01-11T00:00:00", False)],
                           date_to="2026-01-10")

    # Technique: boundary value analysis - one second around an exact time
    def test_exact_times(self):
        self.check_created([("2026-01-10T08:59:59", False),
                            ("2026-01-10T09:00:00", True),
                            ("2026-01-10T17:00:00", True),
                            ("2026-01-10T17:00:01", False)],
                           date_from="2026-01-10T09:00:00",
                           date_to="2026-01-10T17:00:00")

    # Technique: boundary value analysis - smallest range, both dates the same
    def test_same_from_and_to(self):
        bug = self.add_bug()
        self.assert_found([bug], date_from="2026-01-10", date_to="2026-01-10")
        self.assert_found([bug], date_from="2026-01-10T12:00:00",
                          date_to="2026-01-10T12:00:00")

    # Technique: boundary value analysis - from is just after to
    def test_from_just_after_to(self):
        self.assert_rejected("From date cannot be after",
                             date_from="2026-01-11", date_to="2026-01-10")
        self.assert_rejected("From date cannot be after",
                             date_from="2026-01-10T12:00:01",
                             date_to="2026-01-10T12:00:00")

    # Technique: boundary value analysis - keyword with one character
    def test_one_character_keyword(self):
        bug = self.add_bug(title="x")
        self.add_bug()
        self.assert_found([bug], keyword="x")

    # Technique: boundary value analysis - keyword length 0, below the minimum
    def test_empty_keyword(self):
        self.assert_rejected("Keyword cannot be blank", keyword="")

    # Technique: boundary value analysis - one space is still length 0 when
    # stripped, one space and one letter is length 1
    def test_keyword_with_spaces(self):
        bug = self.add_bug(title="x")
        self.assert_rejected("Keyword cannot be blank", keyword=" ")
        self.assert_found([bug], keyword=" x")

    # Technique: boundary value analysis - 1 is not text but "1" is
    def test_keyword_number_and_text(self):
        bug = self.add_bug(title="Error 1")
        self.assert_rejected("Keyword must be text", keyword=1)
        self.assert_found([bug], keyword="1")

    # Technique: boundary value analysis - lists with 0 and 1 values
    def test_list_sizes(self):
        bug = self.add_bug()
        self.assert_rejected("Status list is empty", status=[])
        self.assert_rejected("Severity list is empty", severity=[])
        self.assert_found([bug], status=["Open"], severity=["high"])

    # Technique: boundary value analysis - low, mid-range and high dates
    # inside a range of one month
    def test_dates_low_mid_range_and_high(self):
        self.check_created([("2026-01-05T12:00:00", True),
                            ("2026-01-16T12:00:00", True),
                            ("2026-01-27T12:00:00", True)],
                           date_from="2026-01-01", date_to="2026-01-31")


if __name__ == "__main__":
    unittest.main()
