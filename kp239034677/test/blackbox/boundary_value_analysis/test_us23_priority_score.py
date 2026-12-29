# US23 - Black-box testing: Boundary Value Analysis
# Tool: unittest (run with coverage)
# Tests values on and next to each boundary of affected users
# (0, 1, 10, 100, 1000) and age in days (1, 7, 30). Severity is fixed at
# "low" (10 points) and customer_facing is False so only one input changes.
import unittest

from source.us23_priority_score import PriorityCalculator


class TestUS23BoundaryValueAnalysis(unittest.TestCase):

    def setUp(self):
        self.pc = PriorityCalculator()

    def score_users(self, users):
        return self.pc.calculate_priority_score("low", users, 0, False)

    def score_age(self, days):
        return self.pc.calculate_priority_score("low", 0, days, False)

    # Affected users boundaries
    def test_users_minus_1(self):
        with self.assertRaises(Exception):
            self.score_users(-1)

    def test_users_0(self):
        self.assertEqual(10, self.score_users(0))

    def test_users_1(self):
        self.assertEqual(15, self.score_users(1))

    def test_users_9(self):
        self.assertEqual(15, self.score_users(9))

    def test_users_10(self):
        self.assertEqual(20, self.score_users(10))

    def test_users_99(self):
        self.assertEqual(20, self.score_users(99))

    def test_users_100(self):
        self.assertEqual(30, self.score_users(100))

    def test_users_999(self):
        self.assertEqual(30, self.score_users(999))

    def test_users_1000(self):
        self.assertEqual(40, self.score_users(1000))

    # Age boundaries
    def test_age_minus_1(self):
        with self.assertRaises(Exception):
            self.score_age(-1)

    def test_age_1(self):
        self.assertEqual(10, self.score_age(1))

    def test_age_2(self):
        self.assertEqual(15, self.score_age(2))

    def test_age_7(self):
        self.assertEqual(15, self.score_age(7))

    def test_age_8(self):
        self.assertEqual(20, self.score_age(8))

    def test_age_30(self):
        self.assertEqual(20, self.score_age(30))

    def test_age_31(self):
        self.assertEqual(25, self.score_age(31))


if __name__ == '__main__':
    unittest.main()
