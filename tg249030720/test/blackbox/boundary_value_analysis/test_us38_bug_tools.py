# US38 - Verify a resolved bug
# Black-box technique: Boundary Value Analysis

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsBoundaryValues(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.boss = User("boss", "hash", "admin")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "boss",
                       "high", "high")
        self.bug.status = "Resolved"
        self.bug.assignee = "sam"
        self.notes = "Checked on Chrome, works"

    # Notes length 9: just below the minimum
    def test_notes_length_9(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", "a" * 9)

    # Notes length 10: minimum
    def test_notes_length_10(self):
        status = BugTools.verify_bug(self.bug, self.tan, "pass", "a" * 10)
        self.assertEqual(status, "Closed")

    # Notes length 11: just above the minimum
    def test_notes_length_11(self):
        status = BugTools.verify_bug(self.bug, self.tan, "pass", "a" * 11)
        self.assertEqual(status, "Closed")


if __name__ == "__main__":
    unittest.main()
