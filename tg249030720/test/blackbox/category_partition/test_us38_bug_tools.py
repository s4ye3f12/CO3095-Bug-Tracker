# US38 - Verify a resolved bug
# Black-box technique: Category Partition

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.boss = User("boss", "hash", "admin")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "boss",
                       "high", "high")
        self.bug.status = "Resolved"
        self.bug.assignee = "sam"
        self.notes = "Checked on Chrome, works"

    # Test frame 1 <error>, User = not logged in
    def test_frame_1(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, None, "pass", self.notes)

    # Test frame 2 <error>, User = not a tester
    def test_frame_2(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.sam, "pass", self.notes)

    # Test frame 3 <error>, User = assigned to the bug
    def test_frame_3(self):
        self.bug.assignee = "tan"
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # Test frame 4 <error>, Bug status = not resolved
    def test_frame_4(self):
        self.bug.status = "Open"
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # Test frame 5 <error>, Result = something else
    def test_frame_5(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "maybe", self.notes)

    # Test frame 6 <error>, test notes = under 10 characters
    def test_frame_6(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", "ok")

    # Test frame 7, User = a tester, Bug status = resolved, Result = pass, Test notes = 10 or more characters
    def test_frame_7(self):
        status = BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)
        self.assertEqual(status, "Closed")

    # Test frame 8, User = a tester, Bug status = resolved, Result = fail, Test notes = 10 or more characters
    def test_frame_8(self):
        status = BugTools.verify_bug(self.bug, self.tan, "fail", self.notes)
        self.assertEqual(status, "In Progress")

    # Test frame 9, User = an admin, Bug status = resolved, Result = pass, Test notes = 10 or more characters
    def test_frame_9(self):
        status = BugTools.verify_bug(self.bug, self.boss, "pass", self.notes)
        self.assertEqual(status, "Closed")

    # Test frame 10, User = an admin, Bug status = resolved, Result = fail, Test notes = 10 or more characters
    def test_frame_10(self):
        status = BugTools.verify_bug(self.bug, self.boss, "fail", self.notes)
        self.assertEqual(status, "In Progress")


if __name__ == "__main__":
    unittest.main()