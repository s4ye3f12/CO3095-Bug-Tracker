# US35 - Private bugs
# White-box technique: Branch Coverage

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsBranchCoverage(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bugs = {1: self.bug}

    # set_private: "not logged in" True
    def test_not_logged_in_true(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, None, 1, True, "Security")

    # "not a manager" True
    def test_not_manager_true(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.sam, 1, True, "Security")

    # "bad bug ID" True
    def test_bad_id_true(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 0, True, "Security")

    # "bug not found" True
    def test_not_found_true(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 99, True, "Security")

    # "closed" True
    def test_closed_true(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "Security")

    # "already set" True
    def test_already_set_true(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, False, "")

    # "private with a short reason" True
    def test_short_reason_true(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "abc")

    # every check False (make public)
    def test_make_public(self):
        self.bug.private = True
        bug = BugTools.set_private(self.bugs, self.boss, 1, False, "")
        self.assertFalse(bug.private)

    # can_access_bug: "not logged in" True
    def test_access_not_logged_in_true(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, None, "view"))

    # "wrong action" True
    def test_bad_action_true(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "delete"))

    # "not private" True
    def test_not_private_true(self):
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # "manager" True
    def test_manager_true(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.boss, "view"))

    # "manager" False, "reporter" True
    def test_reporter_true(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.tan, "view"))

    # "reporter" False, "assigned developer" True
    def test_assignee_true(self):
        self.bug.private = True
        self.bug.assignee = "sam"
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # "assigned developer" False
    def test_assignee_false(self):
        self.bug.private = True
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # visible_bugs: "can access" True
    def test_visible_true(self):
        result = BugTools.visible_bugs(self.bugs, self.sam)
        self.assertEqual(result, [self.bug])

    # visible_bugs: "can access" False
    def test_visible_false(self):
        self.bug.private = True
        self.assertEqual(BugTools.visible_bugs(self.bugs, self.sam), [])


if __name__ == "__main__":
    unittest.main()
