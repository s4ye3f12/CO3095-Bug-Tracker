# US39 - Merge duplicate bugs
# White-box technique: Branch Coverage

import unittest

from source.bug_tools import BugTools
from source.models import Bug, Comment, User


class TestBugToolsBranchCoverage(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.sam = User("sam", "hash", "developer")
        self.original = Bug(1, "Crash", "Page crashes", "Website", "tan",
                            "low", "low")
        self.duplicate = Bug(2, "Crash again", "Same crash", "Website",
                             "sam", "high", "urgent")
        self.bugs = {1: self.original, 2: self.duplicate}

    # "not logged in" True
    def test_not_logged_in_true(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, None, 2, 1)

    # "not a manager" True
    def test_not_manager_true(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.sam, 2, 1)

    # "same bug" True
    def test_same_bug_true(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 1, 1)

    # "bug missing" True
    def test_bug_missing_true(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 99, 1)

    # "different project" True
    def test_different_project_true(self):
        self.duplicate.project = "Shop"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # "a bug is closed" True
    def test_closed_true(self):
        self.duplicate.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # "severity higher" True, "priority higher" True,
    # "watcher not there yet" True
    def test_all_true(self):
        self.duplicate.comments.append(Comment(1, "sam", "Also on Chrome"))
        self.duplicate.watchers.append("sam")
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "high")
        self.assertEqual(bug.priority, "urgent")
        self.assertIn("sam", bug.watchers)

    # "severity higher" False, "priority higher" False,
    # "watcher not there yet" False
    def test_all_false(self):
        self.duplicate.watchers.append("sam")
        self.original.watchers.append("sam")
        bug = BugTools.merge_bugs(self.bugs, self.boss, 1, 2)
        self.assertEqual(bug.severity, "high")
        self.assertEqual(bug.watchers, ["sam"])


if __name__ == "__main__":
    unittest.main()
