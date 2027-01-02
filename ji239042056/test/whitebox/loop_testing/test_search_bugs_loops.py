import unittest

from source.constants import STATUSES
from ji239042056.test.search_bugs_base import SearchBugsBase


# n is 5 for the choices because there are 5 statuses. The other loops have no
# maximum, so n = 5 is used for them too.
class TestSearchBugsLoops(SearchBugsBase):
    """US15 - loop testing tests for search_bugs."""

    def check_bugs(self, count):
        bugs = [self.add_bug() for _ in range(count)]
        self.assert_found(bugs)

    def check_choices(self, count):
        # there are 5 statuses, so the sixth one is a repeat
        statuses = (STATUSES + ["Open"])[:count]
        bug = self.add_bug(status=statuses[-1])
        self.assert_found([bug], status=statuses)
        self.assert_rejected("Status is not valid",
                             status=statuses[:-1] + ["Done"])

    def check_comments(self, count):
        bug = self.add_bug()
        for number in range(count):
            self.add_comment(bug, "Comment number " + str(number))
        self.assert_found([bug] if count else [],
                          keyword="number " + str(count - 1))

    # Technique: loop testing - bugs loop in search_bugs, skipped
    def test_bugs_skip(self):
        self.check_bugs(0)

    # Technique: loop testing - bugs loop in search_bugs, 1 iteration
    def test_bugs_one(self):
        self.check_bugs(1)

    # Technique: loop testing - bugs loop in search_bugs, 2 iterations
    def test_bugs_two(self):
        self.check_bugs(2)

    # Technique: loop testing - bugs loop in search_bugs, n - 1 = 4 iterations
    def test_bugs_n_minus_1(self):
        self.check_bugs(4)

    # Technique: loop testing - bugs loop in search_bugs, n = 5 iterations
    def test_bugs_n(self):
        self.check_bugs(5)

    # Technique: loop testing - bugs loop in search_bugs, n + 1 = 6 iterations
    def test_bugs_n_plus_1(self):
        self.check_bugs(6)

    # Technique: loop testing - choices loop in read_choices, skipped because
    # an empty list is an error
    def test_choices_skip(self):
        self.assert_rejected("Status list is empty", status=[])

    # Technique: loop testing - choices loop in read_choices, 1 iteration
    def test_choices_one(self):
        self.check_choices(1)

    # Technique: loop testing - choices loop in read_choices, 2 iterations
    def test_choices_two(self):
        self.check_choices(2)

    # Technique: loop testing - choices loop in read_choices, n - 1 = 4
    # iterations
    def test_choices_n_minus_1(self):
        self.check_choices(4)

    # Technique: loop testing - choices loop in read_choices, n = 5 iterations
    def test_choices_n(self):
        self.check_choices(5)

    # Technique: loop testing - choices loop in read_choices, n + 1 = 6
    # iterations
    def test_choices_n_plus_1(self):
        self.check_choices(6)

    # Technique: loop testing - comments loop in matches_keyword, skipped
    def test_comments_skip(self):
        self.check_comments(0)

    # Technique: loop testing - comments loop in matches_keyword, 1 iteration
    def test_comments_one(self):
        self.check_comments(1)

    # Technique: loop testing - comments loop in matches_keyword, 2 iterations
    def test_comments_two(self):
        self.check_comments(2)

    # Technique: loop testing - comments loop in matches_keyword, n - 1 = 4
    # iterations
    def test_comments_n_minus_1(self):
        self.check_comments(4)

    # Technique: loop testing - comments loop in matches_keyword, n = 5
    # iterations
    def test_comments_n(self):
        self.check_comments(5)

    # Technique: loop testing - comments loop in matches_keyword, n + 1 = 6
    # iterations
    def test_comments_n_plus_1(self):
        self.check_comments(6)

    # Technique: loop testing - texts loop in matches_keyword, it stops after 1
    # iteration for the title, 2 for the description or 3 for a comment (it
    # always has at least 2 texts, so it cannot be skipped)
    def test_texts_stops_early(self):
        bug = self.add_bug(title="first", description="second")
        self.add_comment(bug, "third")
        for keyword in ["first", "second", "third"]:
            with self.subTest(keyword=keyword):
                self.assert_found([bug], keyword=keyword)


if __name__ == "__main__":
    unittest.main()
