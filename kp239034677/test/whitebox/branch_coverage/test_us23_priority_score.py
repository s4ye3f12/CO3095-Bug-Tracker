# US23 - White-box testing: Branch Coverage
# Tool: unittest + coverage (coverage run --branch)
# Each test makes one branch of calculate_priority_score or rank_backlog
# go its true or false way.
import unittest

from source.us23_priority_score import PriorityCalculator


class TestUS23BranchCoverage(unittest.TestCase):

    def setUp(self):
        self.pc = PriorityCalculator()

    # Invalid input branches
    def test_bad_severity(self):
        with self.assertRaises(Exception):
            self.pc.calculate_priority_score("none", 0, 0, False)

    def test_negative_input(self):
        with self.assertRaises(Exception):
            self.pc.calculate_priority_score("low", 0, -1, False)

    # Severity branches (critical / high / medium / low)
    def test_critical(self):
        self.assertEqual(40, self.pc.calculate_priority_score(
            "critical", 0, 0, False))

    def test_high(self):
        self.assertEqual(30, self.pc.calculate_priority_score(
            "high", 0, 0, False))

    def test_medium(self):
        self.assertEqual(20, self.pc.calculate_priority_score(
            "medium", 0, 0, False))

    def test_low(self):
        self.assertEqual(10, self.pc.calculate_priority_score(
            "low", 0, 0, False))

    # Affected users branches
    def test_users_1000_plus(self):
        self.assertEqual(40, self.pc.calculate_priority_score(
            "low", 1500, 0, False))

    def test_users_100_plus(self):
        self.assertEqual(30, self.pc.calculate_priority_score(
            "low", 150, 0, False))

    def test_users_10_plus(self):
        self.assertEqual(20, self.pc.calculate_priority_score(
            "low", 15, 0, False))

    def test_users_1_plus(self):
        self.assertEqual(15, self.pc.calculate_priority_score(
            "low", 3, 0, False))

    # Age branches
    def test_age_over_30(self):
        self.assertEqual(25, self.pc.calculate_priority_score(
            "low", 0, 45, False))

    def test_age_over_7(self):
        self.assertEqual(20, self.pc.calculate_priority_score(
            "low", 0, 14, False))

    def test_age_over_1(self):
        self.assertEqual(15, self.pc.calculate_priority_score(
            "low", 0, 3, False))

    # Customer facing branch
    def test_customer_facing(self):
        self.assertEqual(25, self.pc.calculate_priority_score(
            "low", 0, 0, True))

    # rank_backlog: empty list and equal scores keep their order
    def test_rank_empty(self):
        self.assertEqual([], self.pc.rank_backlog([]))

    def test_rank_ties_keep_order(self):
        bugs = [(1, "high", 0, 0, False), (2, "high", 0, 0, False)]
        self.assertEqual([(1, 30), (2, 30)], self.pc.rank_backlog(bugs))


if __name__ == '__main__':
    unittest.main()
