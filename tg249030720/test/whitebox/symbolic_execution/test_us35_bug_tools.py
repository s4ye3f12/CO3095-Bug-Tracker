# US35 - Private bugs
# White-box technique: Symbolic Execution

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsSymbolic(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bugs = {1: self.bug}

    # path 1: not logged in
    def test_private_path_1(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, None, 1, True, "Security")

    # path 2: logged in AND not a manager
    def test_private_path_2(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.sam, 1, True, "Security")

    # path 3: manager AND bad bug ID
    def test_private_path_3(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 0, True, "Security")

    # path 4: good ID AND bug not found
    def test_private_path_4(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 99, True, "Security")

    # path 5: found AND closed
    def test_private_path_5(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "Security")

    # path 6: not closed AND already set
    def test_private_path_6(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, False, "")

    # path 7: make private AND reason < 5
    def test_private_path_7(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "abc")

    # path 8: make private AND reason >= 5
    def test_private_path_8(self):
        bug = BugTools.set_private(self.bugs, self.boss, 1, True, "Security")
        self.assertTrue(bug.private)

    # path 9: make public
    def test_private_path_9(self):
        self.bug.private = True
        bug = BugTools.set_private(self.bugs, self.boss, 1, False, "")
        self.assertFalse(bug.private)

    # path 1: not logged in
    def test_access_path_1(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, None, "view"))

    # path 2: logged in AND wrong action
    def test_access_path_2(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "delete"))

    # path 3: good action AND not private
    def test_access_path_3(self):
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # path 4: private AND manager
    def test_access_path_4(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.boss, "view"))

    # path 5: not a manager AND reporter
    def test_access_path_5(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.tan, "view"))

    # path 6: not the reporter AND assignee
    def test_access_path_6(self):
        self.bug.private = True
        self.bug.assignee = "sam"
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # path 7: not the assignee
    def test_access_path_7(self):
        self.bug.private = True
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # visible_bugs path 1: no bugs
    def test_visible_path_1(self):
        self.assertEqual(BugTools.visible_bugs({}, self.sam), [])

    # visible_bugs path 2: one bug AND can access
    def test_visible_path_2(self):
        result = BugTools.visible_bugs(self.bugs, self.sam)
        self.assertEqual(result, [self.bug])

    # visible_bugs path 3: one bug AND cannot access
    def test_visible_path_3(self):
        self.bug.private = True
        self.assertEqual(BugTools.visible_bugs(self.bugs, self.sam), [])


if __name__ == "__main__":
    unittest.main()
