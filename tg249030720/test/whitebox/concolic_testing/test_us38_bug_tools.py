# US38 - Verify a resolved bug
# White-box technique: Concolic Testing

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsConcolic(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.boss = User("boss", "hash", "admin")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "boss",
                       "high", "high")
        self.bug.status = "Resolved"
        self.bug.assignee = "sam"
        self.notes = "Checked on Chrome, works"

    # Run 1: starting input, the bug passes
    def test_run_1(self):
        status = BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)
        self.assertEqual(status, "Closed")

    # Run 2: flip "result is pass", so it fails
    def test_run_2(self):
        status = BugTools.verify_bug(self.bug, self.tan, "fail", self.notes)
        self.assertEqual(status, "In Progress")

    # Run 3: flip "notes >= 10", so they are too short
    def test_run_3(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", "ok")

    # Run 4: flip "good result", so it is maybe
    def test_run_4(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "maybe", self.notes)

    # Run 5: flip "resolved", so it is open
    def test_run_5(self):
        self.bug.status = "Open"
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # Run 6: flip "not assigned", so the tester is assigned
    def test_run_6(self):
        self.bug.assignee = "tan"
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # Run 7: flip "tester or admin", so the user is a developer
    def test_run_7(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.sam, "pass", self.notes)

    # Run 8: flip "logged in", so there is no user
    def test_run_8(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, None, "pass", self.notes)


if __name__ == "__main__":
    unittest.main()
