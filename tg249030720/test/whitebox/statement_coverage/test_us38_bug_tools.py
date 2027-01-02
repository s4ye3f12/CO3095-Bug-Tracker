# US38 - Verify a resolved bug
# White-box technique: Statement Coverage

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsStatementCoverage(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.boss = User("boss", "hash", "admin")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "boss",
                       "high", "high")
        self.bug.status = "Resolved"
        self.bug.assignee = "sam"
        self.notes = "Checked on Chrome, works"

    # Runs "You must be logged in"
    def test_not_logged_in(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, None, "pass", self.notes)

    # Runs "Only testers can verify bugs"
    def test_not_tester(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.sam, "pass", self.notes)

    # Runs "You can't verify your own fix"
    def test_own_fix(self):
        self.bug.assignee = "tan"
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # Runs "Only resolved bugs can be verified"
    def test_not_resolved(self):
        self.bug.status = "Open"
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # Runs "Result must be pass or fail"
    def test_bad_result(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "maybe", self.notes)

    # Runs "Test notes must be at least 10 characters"
    def test_short_notes(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", "ok")

    # Runs the comment being added and the bug closed
    def test_pass(self):
        status = BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)
        self.assertEqual(status, "Closed")
        self.assertEqual(len(self.bug.comments), 1)

    # Runs the bug being sent back
    def test_fail(self):
        status = BugTools.verify_bug(self.bug, self.tan, "fail", self.notes)
        self.assertEqual(status, "In Progress")


if __name__ == "__main__":
    unittest.main()
