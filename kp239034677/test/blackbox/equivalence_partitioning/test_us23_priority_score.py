# US23 - Black-box testing: Equivalence Partitioning
# Tool: unittest (run with coverage)
# Each test picks one value from a valid or invalid partition of the inputs.
import unittest

from source.us23_priority_score import PriorityCalculator


class TestUS23EquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.pc = PriorityCalculator()

    # Valid partitions: critical, 1000+ users, older than 30 days, customer
    def test_highest_partitions(self):
        self.assertEqual(100, self.pc.calculate_priority_score(
            "critical", 5000, 60, True))

    # Valid partitions: low, 0 users, new bug, internal
    def test_lowest_partitions(self):
        self.assertEqual(10, self.pc.calculate_priority_score(
            "low", 0, 0, False))

    # Valid partitions: medium, 10-99 users, 2-7 days, internal
    def test_middle_partitions(self):
        self.assertEqual(35, self.pc.calculate_priority_score(
            "medium", 50, 5, False))

    # Invalid partition: severity not in SEVERITIES
    def test_invalid_severity(self):
        with self.assertRaises(Exception):
            self.pc.calculate_priority_score("urgent", 10, 5, False)

    # Invalid partition: negative affected users
    def test_negative_users(self):
        with self.assertRaises(Exception):
            self.pc.calculate_priority_score("high", -5, 5, False)

    # Invalid partition: negative age
    def test_negative_age(self):
        with self.assertRaises(Exception):
            self.pc.calculate_priority_score("high", 5, -5, False)

    # rank_backlog: bugs come back highest score first
    def test_rank_backlog(self):
        bugs = [(1, "low", 0, 0, False), (2, "critical", 5000, 60, True)]
        self.assertEqual([(2, 100), (1, 10)], self.pc.rank_backlog(bugs))


if __name__ == '__main__':
    unittest.main()
