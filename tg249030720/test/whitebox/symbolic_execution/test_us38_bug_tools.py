# US38 - Verify a resolved bug
# White-box technique: Symbolic Execution

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsSymbolic(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.boss = User("boss", "hash", "admin")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "boss",
                       "high", "high")
        self.bug.status = "Resolved"
        self.bug.assignee = "sam"
        self.notes = "Checked on Chrome, works"

    # Path 1: not logged in
    def test_path_1(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, None, "pass", self.notes)

    # Path 2: logged in AND not a tester or admin
    def test_path_2(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.sam, "pass", self.notes)

    # Path 3: tester AND assigned to the bug
    def test_path_3(self):
        self.bug.assignee = "tan"
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # Path 4: not assigned AND not resolved
    def test_path_4(self):
        self.bug.status = "Open"
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # Path 5: resolved AND result not pass or fail
    def test_path_5(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "maybe", self.notes)

    # Path 6: good result AND notes < 10
    def test_path_6(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", "ok")

    # Path 7: notes >= 10 AND result is pass
    def test_path_7(self):
        status = BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)
        self.assertEqual(status, "Closed")

    # Path 8: notes >= 10 AND result is fail
    def test_path_8(self):
        status = BugTools.verify_bug(self.bug, self.tan, "fail", self.notes)
        self.assertEqual(status, "In Progress")


if __name__ == "__main__":
    unittest.main()
