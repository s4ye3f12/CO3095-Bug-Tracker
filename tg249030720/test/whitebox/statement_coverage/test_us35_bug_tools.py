# US35 - Private bugs
# White-box technique: Statement Coverage

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsStatementCoverage(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bugs = {1: self.bug}

    # Runs "You must be logged in"
    def test_not_logged_in(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, None, 1, True, "Security")

    # Runs "Only project managers can change bug privacy"
    def test_not_manager(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.sam, 1, True, "Security")

    # Runs "Bug ID must be a positive number"
    def test_bad_bug_id(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 0, True, "Security")

    # Runs "Bug not found"
    def test_bug_not_found(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 99, True, "Security")

    # Runs "You can't change a closed bug"
    def test_closed_bug(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "Security")

    # Runs "The bug is already set like that"
    def test_already_set(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, False, "")

    # Runs "Please give a reason of at least 5 characters"
    def test_short_reason(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "abc")

    # Runs the history being added and the bug changed
    def test_make_private(self):
        bug = BugTools.set_private(self.bugs, self.boss, 1, True, "Security")
        self.assertTrue(bug.private)
        self.assertEqual(len(bug.history), 1)

    # can_access_bug: runs "return False" for no user
    def test_access_not_logged_in(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, None, "view"))

    # Runs "return False" for a wrong action
    def test_access_bad_action(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "delete"))

    # Runs "return True" for a normal bug
    def test_access_normal_bug(self):
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # Runs "return True" for a manager
    def test_access_manager(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.boss, "view"))

    # Runs "return True" for the reporter
    def test_access_reporter(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.tan, "view"))

    # Runs "return True" for the assigned developer
    def test_access_assignee(self):
        self.bug.private = True
        self.bug.assignee = "sam"
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # Runs the last "return False"
    def test_access_other_user(self):
        self.bug.private = True
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # visible_bugs: runs the bug being added to the result
    def test_visible_bugs(self):
        result = BugTools.visible_bugs(self.bugs, self.sam)
        self.assertEqual(result, [self.bug])


if __name__ == "__main__":
    unittest.main()
