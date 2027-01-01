# US37 - Tag bugs
# White-box technique: Branch Coverage

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsBranchCoverage(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "team member")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bug.tags = ["ui"]

    # "not logged in" True
    def test_not_logged_in_true(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, None, "add", "login")

    # "closed" True
    def test_closed_true(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "login")

    # "action is add" True, "bad length" True
    def test_bad_length_true(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "a")

    # "has capitals" True
    def test_capitals_true(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "Login")

    # "already there" True
    def test_already_there_true(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "ui")

    # "5 tags" True
    def test_too_many_true(self):
        self.bug.tags = ["ui", "login", "crash", "mobile", "urgent"]
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "slow")

    # every add check False
    def test_add_all_false(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "add", "login")
        self.assertIn("login", tags)

    # "action is remove" True, "not on the bug" True
    def test_remove_missing_true(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "remove", "login")

    # "not on the bug" False
    def test_remove_false(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "remove", "ui")
        self.assertNotIn("ui", tags)

    # "action is add" False, "action is remove" False
    def test_wrong_action(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "rename", "ui")


if __name__ == "__main__":
    unittest.main()
