# US39 - Merge duplicate bugs
# Black-box technique: Equivalence Partitioning

import unittest

from source.bug_tools import BugTools
from source.models import Bug, Comment, User


class TestBugToolsEquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.sam = User("sam", "hash", "developer")
        self.original = Bug(1, "Crash", "Page crashes", "Website", "tan",
                            "low", "low")
        self.duplicate = Bug(2, "Crash again", "Same crash", "Website",
                             "sam", "high", "urgent")
        self.bugs = {1: self.original, 2: self.duplicate}

    # valid: merge where the duplicate has higher severity and priority,
    # a comment and a watcher
    def test_merge_higher(self):
        self.duplicate.comments.append(Comment(1, "sam", "Also on Chrome"))
        self.duplicate.watchers.append("sam")
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "high")
        self.assertEqual(len(bug.comments), 1)
        self.assertIn("sam", bug.watchers)
        self.assertEqual(self.duplicate.status, "Closed")

    # valid: merge where the duplicate has lower severity and priority
    def test_merge_lower(self):
        bug = BugTools.merge_bugs(self.bugs, self.boss, 1, 2)
        self.assertEqual(bug.severity, "high")
        self.assertEqual(self.original.status, "Closed")

    # invalid: not logged in
    def test_not_logged_in(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, None, 2, 1)

    # invalid: not a manager
    def test_not_manager(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.sam, 2, 1)

    # invalid: merging a bug into itself
    def test_same_bug(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 1, 1)

    # invalid: a bug does not exist
    def test_bug_missing(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 99, 1)

    # invalid: bugs are in different projects
    def test_different_project(self):
        self.duplicate.project = "Shop"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # invalid: a bug is closed
    def test_bug_closed(self):
        self.duplicate.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)


if __name__ == "__main__":
    unittest.main()
