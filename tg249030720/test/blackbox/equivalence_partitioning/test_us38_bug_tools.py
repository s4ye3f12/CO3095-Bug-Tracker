# US38 - Verify a resolved bug
# Black-box technique: Equivalence Partitioning

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsEquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.boss = User("boss", "hash", "admin")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "boss",
                       "high", "high")
        self.bug.status = "Resolved"
        self.bug.assignee = "sam"
        self.notes = "Checked on Chrome, works"

    # Valid: tester passes the bug
    def test_pass(self):
        status = BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)
        self.assertEqual(status, "Closed")

    # Valid: tester fails the bug
    def test_fail(self):
        status = BugTools.verify_bug(self.bug, self.tan, "fail", self.notes)
        self.assertEqual(status, "In Progress")
        self.assertEqual(self.bug.assignee, "sam")

    # Invalid: not logged in
    def test_not_logged_in(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, None, "pass", self.notes)

    # Invalid: not a tester
    def test_not_tester(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.sam, "pass", self.notes)

    # Invalid: tester is assigned to the bug
    def test_own_fix(self):
        self.bug.assignee = "tan"
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # Invalid: bug is not resolved
    def test_not_resolved(self):
        self.bug.status = "Open"
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # Invalid: result is not pass or fail
    def test_bad_result(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "maybe", self.notes)

    # Invalid: test notes too short
    def test_short_notes(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", "ok")


if __name__ == "__main__":
    unittest.main()
