# US39 - Merge duplicate bugs
# Black-box technique: Category Partition

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.sam = User("sam", "hash", "developer")
        self.original = Bug(1, "Crash", "Page crashes", "Website", "tan",
                            "low", "low")
        self.duplicate = Bug(2, "Crash again", "Same crash", "Website",
                             "sam", "high", "urgent")
        self.bugs = {1: self.original, 2: self.duplicate}

    # Test frame 1 <error>, User = not logged in
    def test_frame_1(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, None, 2, 1)

    # Test frame 2 <error>, User = not a manager
    def test_frame_2(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.sam, 2, 1)

    # Test frame 3 <error>, Bug IDs = the same
    def test_frame_3(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 1, 1)

    # Test frame 4 <error>, Both bugs exist = no
    def test_frame_4(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 99, 1)

    # Test frame 5 <error>, Same project = no
    def test_frame_5(self):
        self.duplicate.project = "Shop"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # Test frame 6 <error>, Bug status = one is closed
    def test_frame_6(self):
        self.duplicate.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # Test frame 7, a manager, different, both exist, same project,
    # both open, Duplicate severity = higher, Duplicate priority = higher
    def test_frame_7(self):
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "high")
        self.assertEqual(bug.priority, "urgent")

    # Test frame 8, a manager, different, both exist, same project,
    # both open, Duplicate severity = higher, Duplicate priority = not higher
    def test_frame_8(self):
        self.duplicate.priority = "low"
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "high")
        self.assertEqual(bug.priority, "low")

    # Test frame 9, a manager, different, both exist, same project,
    # both open, Duplicate severity = not higher, Duplicate priority = higher
    def test_frame_9(self):
        self.duplicate.severity = "low"
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "low")
        self.assertEqual(bug.priority, "urgent")

    # Test frame 10, a manager, different, both exist, same project,
    # both open, Duplicate severity = not higher,
    # Duplicate priority = not higher
    def test_frame_10(self):
        bug = BugTools.merge_bugs(self.bugs, self.boss, 1, 2)
        self.assertEqual(bug.severity, "high")
        self.assertEqual(bug.priority, "urgent")


if __name__ == "__main__":
    unittest.main()