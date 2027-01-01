# US35 - Private bugs
# White-box technique: Concolic Testing

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsConcolic(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bugs = {1: self.bug}

    # run 1: starting input, the bug is made private
    def test_private_run_1(self):
        bug = BugTools.set_private(self.bugs, self.boss, 1, True, "Security")
        self.assertTrue(bug.private)

    # run 2: flip "reason >= 5", so it is too short
    def test_private_run_2(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "abc")

    # run 3: flip "make private", so it is made public
    def test_private_run_3(self):
        self.bug.private = True
        bug = BugTools.set_private(self.bugs, self.boss, 1, False, "")
        self.assertFalse(bug.private)

    # run 4: flip "not already set"
    def test_private_run_4(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, False, "")

    # run 5: flip "not closed", so it is closed
    def test_private_run_5(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "Security")

    # run 6: flip "bug found", so it is not
    def test_private_run_6(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 99, True, "Security")

    # run 7: flip "good bug ID", so it is 0
    def test_private_run_7(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 0, True, "Security")

    # run 8: flip "manager", so user is a developer
    def test_private_run_8(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.sam, 1, True, "Security")

    # run 9: flip "logged in", so there is no user
    def test_private_run_9(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, None, 1, True, "Security")

    # run 1: starting input, a normal bug
    def test_access_run_1(self):
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # run 2: flip "not private", so it is private
    def test_access_run_2(self):
        self.bug.private = True
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # run 3: flip "not the assignee"
    def test_access_run_3(self):
        self.bug.private = True
        self.bug.assignee = "sam"
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # run 4: flip "not the reporter"
    def test_access_run_4(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.tan, "view"))

    # run 5: flip "not a manager"
    def test_access_run_5(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.boss, "view"))

    # run 6: flip "good action", so it is delete
    def test_access_run_6(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "delete"))

    # run 7: flip "logged in", so there is no user
    def test_access_run_7(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, None, "view"))

    # visible_bugs run 1: starting input, one normal bug
    def test_visible_run_1(self):
        result = BugTools.visible_bugs(self.bugs, self.sam)
        self.assertEqual(result, [self.bug])

    # visible_bugs run 2: flip "can access", so it is private
    def test_visible_run_2(self):
        self.bug.private = True
        self.assertEqual(BugTools.visible_bugs(self.bugs, self.sam), [])

    # visible_bugs run 3: flip "loop runs", so there are no bugs
    def test_visible_run_3(self):
        self.assertEqual(BugTools.visible_bugs({}, self.sam), [])


if __name__ == "__main__":
    unittest.main()
