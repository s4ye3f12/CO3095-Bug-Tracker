# US37 - Tag bugs
# Black-box technique: Equivalence Partitioning

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsEquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "team member")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bug.tags = ["ui"]

    # Valid: add a new tag
    def test_add_valid(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "add", "login")
        self.assertIn("login", tags)

    # Valid: remove a tag
    def test_remove_valid(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "remove", "ui")
        self.assertNotIn("ui", tags)

    # Invalid: not logged in
    def test_not_logged_in(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, None, "add", "login")

    # Invalid: bug is closed
    def test_closed_bug(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "login")

    # Invalid: tag too short
    def test_tag_too_short(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "a")

    # Invalid: tag too long
    def test_tag_too_long(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "a" * 30)

    # Invalid: tag has capital letters
    def test_tag_capitals(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "Login")

    # Invalid: tag already on the bug
    def test_tag_already_there(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "ui")

    # Invalid: bug already has 5 tags
    def test_too_many_tags(self):
        self.bug.tags = ["ui", "login", "crash", "mobile", "urgent"]
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "slow")

    # Invalid: tag to remove is not on the bug
    def test_remove_missing(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "remove", "login")

    # Invalid: action is not add or remove
    def test_wrong_action(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "rename", "ui")


if __name__ == "__main__":
    unittest.main()
