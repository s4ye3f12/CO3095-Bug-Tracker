# US39 - Merge duplicate bugs
# White-box technique: Condition Testing

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsConditionTesting(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.sam = User("sam", "hash", "developer")
        self.original = Bug(1, "Crash", "Page crashes", "Website", "tan",
                            "low", "low")
        self.duplicate = Bug(2, "Crash again", "Same crash", "Website",
                             "sam", "high", "urgent")
        self.bugs = {1: self.original, 2: self.duplicate}

    # "user is None" True
    def test_user_none(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, None, 2, 1)

    # "user is None" False, "not active" True
    def test_user_not_active(self):
        self.boss.active = False
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # "user is None" False, "not active" False
    def test_user_active(self):
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "high")

    # "duplicate missing" True
    def test_duplicate_missing(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 99, 1)

    # "duplicate missing" False, "original missing" True
    def test_original_missing(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 99)

    # "duplicate closed" True
    def test_duplicate_closed(self):
        self.duplicate.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # "duplicate closed" False, "original closed" True
    def test_original_closed(self):
        self.original.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # "not a manager" True
    def test_not_manager(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.sam, 2, 1)

    # "same bug" True
    def test_same_bug(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 1, 1)

    # "different project" True
    def test_different_project(self):
        self.duplicate.project = "Shop"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # "severity higher" False, " priority higher" False
    def test_not_higher(self):
        bug = BugTools.merge_bugs(self.bugs, self.boss, 1, 2)
        self.assertEqual(bug.severity, "high")

    # "watcher not there yet" True
    def test_new_watcher(self):
        self.duplicate.watchers.append("sam")
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertIn("sam", bug.watchers)

    # "watcher not there yet" False
    def test_watcher_already_there(self):
        self.duplicate.watchers.append("sam")
        self.original.watchers.append("sam")
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.watchers, ["sam"])


if __name__ == "__main__":
    unittest.main()
