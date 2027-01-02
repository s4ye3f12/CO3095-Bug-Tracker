# US39 - Merge duplicate bugs
# Black-box technique: Boundary Value Analysis

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsBoundaryValues(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.sam = User("sam", "hash", "developer")
        self.original = Bug(1, "Crash", "Page crashes", "Website", "tan",
                            "low", "low")
        self.duplicate = Bug(2, "Crash again", "Same crash", "Website",
                             "sam", "high", "urgent")
        self.bugs = {1: self.original, 2: self.duplicate}

    # duplicate severity one level lower than the original
    def test_severity_one_lower(self):
        self.original.severity = "medium"
        self.duplicate.severity = "low"
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "medium")

    # duplicate severity the same as the original
    def test_severity_same(self):
        self.duplicate.severity = "low"
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "low")

    # duplicate severity one level higher than the original
    def test_severity_one_higher(self):
        self.duplicate.severity = "medium"
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "medium")

    # duplicate priority one level lower than the original
    def test_priority_one_lower(self):
        self.original.priority = "medium"
        self.duplicate.priority = "low"
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.priority, "medium")

    # duplicate priority the same as the original
    def test_priority_same(self):
        self.duplicate.priority = "low"
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.priority, "low")

    # duplicate priority one level higher than the original
    def test_priority_one_higher(self):
        self.duplicate.priority = "medium"
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.priority, "medium")


if __name__ == "__main__":
    unittest.main()
