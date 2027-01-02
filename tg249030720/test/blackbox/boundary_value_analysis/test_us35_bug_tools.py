# US35 - Private bugs
# Black-box technique: Boundary Value Analysis

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsBoundaryValues(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bugs = {1: self.bug}

    # Bug ID 0: just below the smallest valid ID
    def test_bug_id_0(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 0, True, "Security")

    # Bug ID 1: the smallest valid ID
    def test_bug_id_1(self):
        bug = BugTools.set_private(self.bugs, self.boss, 1, True, "Security")
        self.assertTrue(bug.private)

    # Reason length 4: just below the minimum
    def test_reason_length_4(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "abcd")

    # Reason length 5: minimum
    def test_reason_length_5(self):
        bug = BugTools.set_private(self.bugs, self.boss, 1, True, "abcde")
        self.assertTrue(bug.private)

    # Reason length 6: just above the minimum
    def test_reason_length_6(self):
        bug = BugTools.set_private(self.bugs, self.boss, 1, True, "abcdef")
        self.assertTrue(bug.private)

    # visible_bugs with 0 bugs
    def test_visible_0_bugs(self):
        self.assertEqual(BugTools.visible_bugs({}, self.sam), [])

    # visible_bugs with 1 bug
    def test_visible_1_bug(self):
        result = BugTools.visible_bugs(self.bugs, self.sam)
        self.assertEqual(result, [self.bug])


if __name__ == "__main__":
    unittest.main()