# US39 - Merge duplicate bugs
# White-box technique: Concolic Testing

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsConcolic(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.sam = User("sam", "hash", "developer")
        self.original = Bug(1, "Crash", "Page crashes", "Website", "tan",
                            "low", "low")
        self.duplicate = Bug(2, "Crash again", "Same crash", "Website",
                             "sam", "high", "urgent")
        self.bugs = {1: self.original, 2: self.duplicate}

    # Run 1: starting input, severity and priority both higher
    def test_run_1(self):
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.priority, "urgent")

    # Run 2: flip "priority higher", so it is not higher
    def test_run_2(self):
        self.duplicate.priority = "low"
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.priority, "low")

    # Run 3: flip "severity higher", so it is not higher
    def test_run_3(self):
        self.duplicate.severity = "low"
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.severity, "low")

    # Run 4: flip "priority higher" as well, so neither is higher
    def test_run_4(self):
        bug = BugTools.merge_bugs(self.bugs, self.boss, 1, 2)
        self.assertEqual(bug.severity, "high")

    # Run 5: flip "both open", so the duplicate is closed
    def test_run_5(self):
        self.duplicate.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # Run 6: flip "same project", so it is a different project
    def test_run_6(self):
        self.duplicate.project = "Shop"
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 2, 1)

    # Run 7: flip "both exist", so the duplicate is missing
    def test_run_7(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 99, 1)

    # Run 8: flip "different bugs", so it is the same bug
    def test_run_8(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.boss, 1, 1)

    # Run 9: flip "manager", so the user is a developer
    def test_run_9(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, self.sam, 2, 1)

    # Run 10: flip "logged in", so there is no user
    def test_run_10(self):
        with self.assertRaises(ValueError):
            BugTools.merge_bugs(self.bugs, None, 2, 1)


if __name__ == "__main__":
    unittest.main()
