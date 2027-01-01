# US37 - Tag bugs
# White-box technique: Concolic Testing

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsConcolic(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "team member")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bug.tags = ["ui"]

    # Run 1: starting input, a tag is added
    def test_run_1(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "add", "login")
        self.assertIn("login", tags)

    # Run 2: flip "fewer than 5 tags", so there are 5
    def test_run_2(self):
        self.bug.tags = ["ui", "login", "crash", "mobile", "urgent"]
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "slow")

    # Run 3: flip "not there", so the tag is already there
    def test_run_3(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "ui")

    # Run 4: flip "lowercase", so it has capitals
    def test_run_4(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "Login")

    # Run 5: flip "good length", so it is too short
    def test_run_5(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "a")

    # Run 6: flip "action is add", so it is remove
    def test_run_6(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "remove", "ui")
        self.assertNotIn("ui", tags)

    # Run 7: flip "on the bug", so it is not
    def test_run_7(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "remove", "login")

    # Run 8: flip "action is remove", so it is rename
    def test_run_8(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "rename", "ui")

    # Run 9: flip "not closed", so it is closed
    def test_run_9(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "login")

    # Run 10: flip "logged in", so there is no user
    def test_run_10(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, None, "add", "login")


if __name__ == "__main__":
    unittest.main()
