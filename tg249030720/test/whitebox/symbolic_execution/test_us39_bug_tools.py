# US39 - Merge duplicate bugs
# White-box technique: Symbolic Execution

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsSymbolic(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.sam = User("sam", "hash", "developer")
        self.original = Bug(1, "Crash", "Page crashes", "Website", "tan",
                            "low", "low")
        self.duplicate = Bug(2, "Crash again", "Same crash", "Website",
                             "sam", "high", "urgent")
        self.bugs = {1: self.original, 2: self.duplicate}

    # Path 1: not logged in
    def test_path_1(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, None, 2, 1)

    # Path 2: logged in AND not a manager
    def test_path_2(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.sam, 2, 1)

    # Path 3: manager AND same bug
    def test_path_3(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 1, 1)

    # Path 4: different AND a bug is missing
    def test_path_4(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 99, 1)

    # Path 5: both exist AND different project
    def test_path_5(self):
        self.duplicate.project = "Shop"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # Path 6: same project AND a bug is closed
    def test_path_6(self):
        self.duplicate.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # Path 7: both open AND severity higher AND priority higher
    def test_path_7(self):
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "high")
        self.assertEqual(bug.priority, "urgent")

    # Path 8: both open AND severity higher AND priority not higher
    def test_path_8(self):
        self.duplicate.priority = "low"
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "high")
        self.assertEqual(bug.priority, "low")

    # Path 9: both open AND severity not higher AND priority higher
    def test_path_9(self):
        self.duplicate.severity = "low"
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "low")
        self.assertEqual(bug.priority, "urgent")

    # Path 10: both open AND severity not higher AND priority not higher
    def test_path_10(self):
        bug = BugTools.merge_bugs(self.bugs, self.boss, 1, 2)
        self.assertEqual(bug.severity, "high")
        self.assertEqual(bug.priority, "urgent")


if __name__ == "__main__":
    unittest.main()
