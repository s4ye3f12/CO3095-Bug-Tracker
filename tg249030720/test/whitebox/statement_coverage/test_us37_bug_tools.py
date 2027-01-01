# US37 - Tag bugs
# White-box technique: Statement Coverage

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsStatementCoverage(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "team member")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bug.tags = ["ui"]

    # Runs "You must be logged in"
    def test_not_logged_in(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, None, "add", "login")

    # Runs "You can't tag a closed bug"
    def test_closed_bug(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "login")

    # Runs "Tag must be 2 to 20 characters"
    def test_bad_length(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "a")

    # Runs "Tags must be lowercase"
    def test_capitals(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "Login")

    # Runs "The bug already has this tag"
    def test_already_there(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "ui")

    # Runs "A bug can have at most 5 tags"
    def test_too_many(self):
        self.bug.tags = ["ui", "login", "crash", "mobile", "urgent"]
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "slow")

    # Runs the tag being added
    def test_add(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "add", "login")
        self.assertIn("login", tags)

    # Runs "The bug does not have this tag"
    def test_remove_missing(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "remove", "login")

    # Runs the tag being removed
    def test_remove(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "remove", "ui")
        self.assertNotIn("ui", tags)

    # Runs "Action must be add or remove"
    def test_wrong_action(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "rename", "ui")


if __name__ == "__main__":
    unittest.main()
