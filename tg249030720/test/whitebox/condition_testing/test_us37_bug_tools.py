# US37 - Tag bugs
# White-box technique: Condition Testing

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsConditionTesting(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "team member")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bug.tags = ["ui"]

    # "user is None" True
    def test_user_none(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, None, "add", "login")

    # "user is None" False, "not active" True
    def test_user_not_active(self):
        self.tan.active = False
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "login")

    # "user is None" False, "not active" False
    def test_user_active(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "add", "login")
        self.assertIn("login", tags)

    # "length < 2" True
    def test_length_under_2(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "a")

    # "length < 2" False, "length > 20" True
    def test_length_over_20(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "a" * 30)

    # "closed" True
    def test_closed(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "login")

    # "has capitals" True
    def test_capitals(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "Login")

    # "already there" True
    def test_already_there(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "ui")

    # "5 tags" True
    def test_too_many(self):
        self.bug.tags = ["ui", "login", "crash", "mobile", "urgent"]
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "slow")

    # "not on the bug" True
    def test_remove_missing(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "remove", "login")

    # "not on the bug" False
    def test_remove(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "remove", "ui")
        self.assertNotIn("ui", tags)

    # "action is add" False, "action is remove" False
    def test_wrong_action(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "rename", "ui")


if __name__ == "__main__":
    unittest.main()
    