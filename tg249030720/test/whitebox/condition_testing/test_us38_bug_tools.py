# US38 - Verify a resolved bug
# White-box technique: Condition Testing

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsConditionTesting(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.boss = User("boss", "hash", "admin")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "boss",
                       "high", "high")
        self.bug.status = "Resolved"
        self.bug.assignee = "sam"
        self.notes = "Checked on Chrome, works"

    # "user is None" True
    def test_user_none(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, None, "pass", self.notes)

    # "user is None" False, "not active" True
    def test_user_not_active(self):
        self.tan.active = False
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # "user is None" False, "not active" False
    def test_user_active(self):
        status = BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)
        self.assertEqual(status, "Closed")

    # "not tester" True, "not admin"  True
    def test_developer(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.sam, "pass", self.notes)

    # "not tester" True, "not admin" False
    def test_admin(self):
        status = BugTools.verify_bug(self.bug, self.boss, "pass", self.notes)
        self.assertEqual(status, "Closed")

    # "not tester" False
    def test_tester(self):
        status = BugTools.verify_bug(self.bug, self.tan, "fail", self.notes)
        self.assertEqual(status, "In Progress")

    # "not pass" True, "not fail" True
    def test_result_maybe(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "maybe", self.notes)

    # "not pass" True, "not fail" False
    def test_result_fail(self):
        status = BugTools.verify_bug(self.bug, self.boss, "fail", self.notes)
        self.assertEqual(status, "In Progress")

    # "not pass" False
    def test_result_pass(self):
        status = BugTools.verify_bug(self.bug, self.boss, "pass", self.notes)
        self.assertEqual(status, "Closed")

    # "own fix" True
    def test_own_fix(self):
        self.bug.assignee = "tan"
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # "not resolved" True
    def test_not_resolved(self):
        self.bug.status = "Open"
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", self.notes)

    # "short notes" True
    def test_short_notes(self):
        with self.assertRaises(ValueError):
            BugTools.verify_bug(self.bug, self.tan, "pass", "ok")


if __name__ == "__main__":
    unittest.main()
