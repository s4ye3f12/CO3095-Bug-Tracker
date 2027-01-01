# US35 - Private bugs
# Black-box technique: Category Partition

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bugs = {1: self.bug}

    # frame 1 <error>, User = not logged in
    def test_private_frame_1(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, None, 1, True, "Security")

    # frame 2 <error>, User = not a manager
    def test_private_frame_2(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.sam, 1, True, "Security")

    # frame 3 <error>, Bug ID = not a positive number
    def test_private_frame_3(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, -3, True, "Security")

    # frame 4 <error>, Bug ID = not found
    def test_private_frame_4(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 99, True, "Security")

    # frame 5 <error>, Bug status = closed
    def test_private_frame_5(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "Security")

    # frame 6 <error>, Change = same as now
    def test_private_frame_6(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, False, "")

    # frame 7 <error>, Reason = under 5 characters
    def test_private_frame_7(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "abc")

    # frame 8, User = a manager, Bug ID = found, Bug status = not closed, Change = make private, reason = 5 or more characters
    def test_private_frame_8(self):
        bug = BugTools.set_private(self.bugs, self.boss, 1, True, "Security")
        self.assertTrue(bug.private)

    # frame 9, User = a manager, Bug ID = found, Bug status = not closed, change = make public
    def test_private_frame_9(self):
        self.bug.private = True
        bug = BugTools.set_private(self.bugs, self.boss, 1, False, "")
        self.assertFalse(bug.private)

    # frame 1 <error>, user = not logged in
    def test_access_frame_1(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, None, "view"))

    # frame 2 <error>, Action = something else
    def test_access_frame_2(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "delete"))

    # frame 3 <single>, Action = comment
    def test_access_frame_3(self):
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "comment"))

    # frame 4, User = logged in, Action = view, Bug = normal
    def test_access_frame_4(self):
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # frame 5, User = logged in, Action = view, Bug = private, Who user is = a manager
    def test_access_frame_5(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.boss, "view"))

    # frame 6, User = logged in, Action = view, Bug = private, Who the user is = the reporter
    def test_access_frame_6(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.tan, "view"))

    # frame 7, User = logged in, Action = view, Bug = private, Who the user is = the assigned developer
    def test_access_frame_7(self):
        self.bug.private = True
        self.bug.assignee = "sam"
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # frame 8, User = logged in, Action = view, Bug = private, Who the user is = someone else
    def test_access_frame_8(self):
        self.bug.private = True
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # visible_bugs frame 1 <single>, Number of bugs = none
    def test_visible_frame_1(self):
        self.assertEqual(BugTools.visible_bugs({}, self.sam), [])

    # visible_bugs frame 2, Number of bugs = one or more, Private bugs in the list = none
    def test_visible_frame_2(self):
        result = BugTools.visible_bugs(self.bugs, self.sam)
        self.assertEqual(result, [self.bug])

    # visible_bugs frame 3, Number of bugs = one or more, Private bugs in the list = some, User can see private bugs = yes
    def test_visible_frame_3(self):
        self.bug.private = True
        result = BugTools.visible_bugs(self.bugs, self.boss)
        self.assertEqual(result, [self.bug])

    # visible_bugs frame 4, Number of bugs = one or more, Private bugs in the list = some, User can see private bugs = no
    def test_visible_frame_4(self):
        self.bug.private = True
        self.assertEqual(BugTools.visible_bugs(self.bugs, self.sam), [])


if __name__ == "__main__":
    unittest.main()
