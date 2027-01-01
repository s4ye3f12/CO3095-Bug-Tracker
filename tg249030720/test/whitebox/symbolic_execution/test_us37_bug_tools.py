# US37 - Tag bugs
# White-box technique: Symbolic Execution

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsSymbolic(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "team member")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bug.tags = ["ui"]

    # Path 1: not logged in
    def test_path_1(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, None, "add", "login")

    # Path 2: logged in AND closed
    def test_path_2(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "login")

    # Path 3: not closed AND add AND bad length
    def test_path_3(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "a")

    # Path 4: add AND good length AND has capitals
    def test_path_4(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "Login")

    # Path 5: lowercase AND already there
    def test_path_5(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "ui")

    # Path 6: not there AND 5 tags
    def test_path_6(self):
        self.bug.tags = ["ui", "login", "crash", "mobile", "urgent"]
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "slow")

    # Path 7: not there AND fewer than 5 tags
    def test_path_7(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "add", "login")
        self.assertIn("login", tags)

    # Path 8: remove AND not on the bug
    def test_path_8(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "remove", "login")

    # Path 9: remove AND on the bug
    def test_path_9(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "remove", "ui")
        self.assertNotIn("ui", tags)

    # Path 10: action not add AND not remove
    def test_path_10(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "rename", "ui")


if __name__ == "__main__":
    unittest.main()
