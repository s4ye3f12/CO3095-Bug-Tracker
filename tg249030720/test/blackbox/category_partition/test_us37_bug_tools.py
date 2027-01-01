# US37 - Tag bugs
# Black-box technique: Category Partition

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "team member")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bug.tags = ["ui"]

    # Test frame 1 <error>, User = not logged in
    def test_frame_1(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, None, "add", "login")

    # Test frame 2 <error>, Bug status = closed
    def test_frame_2(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "login")

    # Test frame 3 <error>, Action = something else
    def test_frame_3(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "rename", "ui")

    # Test frame 4 <error>, Tag length = under 2
    def test_frame_4(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "a")

    # Test frame 5 <error>, Tag length = over 20
    def test_frame_5(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "a" * 30)

    # Test frame 6 <error>, Tag letters = has capitals
    def test_frame_6(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "Login")

    # Test frame 7 <error>, Tag already on the bug = yes
    def test_frame_7(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "ui")

    # Test frame 8 <error>, Number of tags = 5
    def test_frame_8(self):
        self.bug.tags = ["ui", "login", "crash", "mobile", "urgent"]
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "slow")

    # Test frame 9 <error>, Tag to remove = not on the bug
    def test_frame_9(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "remove", "login")

    # Test frame 10, User = logged in, Bug status = not closed, Action = add, Tag length = 2 to 20, Tag letters = lowercase, Tag already on the bug = no, Number of tags = fewer than 5
    def test_frame_10(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "add", "login")
        self.assertIn("login", tags)

    # Test frame 11, User = logged in, Bug status = not closed, Action = remove, tag to remove = on the bug
    def test_frame_11(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "remove", "ui")
        self.assertNotIn("ui", tags)


if __name__ == "__main__":
    unittest.main()
