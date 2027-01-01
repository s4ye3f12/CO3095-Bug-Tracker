# US35 - Private bugs
# Black-box technique: Equivalence Partitioning

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsEquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bugs = {1: self.bug}

# set_private

    # valid: a manager makes a bug private
    def test_make_private(self):
        bug = BugTools.set_private(self.bugs, self.boss, 1, True, "Security")
        self.assertTrue(bug.private)

    # valid: a manager makes a private bug public
    def test_make_public(self):
        self.bug.private = True
        bug = BugTools.set_private(self.bugs, self.boss, 1, False, "")
        self.assertFalse(bug.private)

    # invalid: not logged in
    def test_not_logged_in(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, None, 1, True, "Security")

    # invalid: not a manager
    def test_not_manager(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.sam, 1, True, "Security")

    # invalid: bug ID is not a positive number
    def test_bad_bug_id(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, -3, True, "Security")

    # invalid: bug does not exist
    def test_bug_not_found(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 99, True, "Security")

    # invalid: bug is closed
    def test_closed_bug(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "Security")

    # invalid: bug is already set like that
    def test_already_set(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, False, "")

    # invalid: reason too short
    def test_short_reason(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "abc")

# can_access_bug

    # valid: anyone can view a normal bug
    def test_view_normal_bug(self):
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # invalid: not logged in
    def test_access_not_logged_in(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, None, "view"))

    # invalid: action is not view or comment
    def test_access_bad_action(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "delete"))

    # private: a manager can view it
    def test_private_manager(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.boss, "view"))

    # private: the reporter can view it
    def test_private_reporter(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.tan, "view"))

    # private: the assigned developer can view it
    def test_private_assignee(self):
        self.bug.private = True
        self.bug.assignee = "sam"
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # private: anyone else cannot view it
    def test_private_other_user(self):
        self.bug.private = True
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # visible_bugs: a normal bug is shown
    def test_visible_normal_bug(self):
        result = BugTools.visible_bugs(self.bugs, self.sam)
        self.assertEqual(result, [self.bug])

    # visible_bugs: a private bug is hidden from other users
    def test_visible_private_bug(self):
        self.bug.private = True
        self.assertEqual(BugTools.visible_bugs(self.bugs, self.sam), [])


if __name__ == "__main__":
    unittest.main()