# US39 - Merge duplicate bugs
# White-box technique: Statement Coverage

import unittest

from source.bug_tools import BugTools
from source.models import Bug, Comment, User


class TestBugToolsStatementCoverage(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.sam = User("sam", "hash", "developer")
        self.original = Bug(1, "Crash", "Page crashes", "Website", "tan",
                            "low", "low")
        self.duplicate = Bug(2, "Crash again", "Same crash", "Website",
                             "sam", "high", "urgent")
        self.bugs = {1: self.original, 2: self.duplicate}

    # Runs "You must be logged in"
    def test_not_logged_in(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, None, 2, 1)

    # Runs "Only project managers can merge bugs"
    def test_not_manager(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.sam, 2, 1)

    # Runs "A bug can't be merged into itself"
    def test_same_bug(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 1, 1)

    # Runs "Both bugs must exist"
    def test_bug_missing(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 99, 1)

    # Runs "Both bugs must be in the same project"
    def test_different_project(self):
        self.duplicate.project = "Shop"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # Runs "closed bugs can't be merged"
    def test_closed_bug(self):
        self.duplicate.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # Runs the merge: severity, priority, comment and watcher all move
    def test_merge(self):
        self.duplicate.comments.append(Comment(1, "sam", "Also on Chrome"))
        self.duplicate.watchers.append("sam")
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "high")
        self.assertEqual(bug.priority, "urgent")
        self.assertIn("sam", bug.watchers)
        self.assertEqual(self.duplicate.status, "Closed")


if __name__ == "__main__":
    unittest.main()
