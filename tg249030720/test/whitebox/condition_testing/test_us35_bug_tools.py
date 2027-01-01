# US35 - Private bugs
# White-box technique: Condition Testing

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsConditionTesting(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bugs = {1: self.bug}

    # "user is None" True
    def test_user_none(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, None, 1, True, "Security")

    # "user is None" False, "not active" True
    def test_user_not_active(self):
        self.boss.active = False
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "Security")

    # "user is None" False, "not active" False
    def test_user_active(self):
        bug = BugTools.set_private(self.bugs, self.boss, 1, True, "Security")
        self.assertTrue(bug.private)

    # "not a whole number" True
    def test_id_not_whole_number(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, "1", True, "Security")

    # "not a whole number" False, "ID <= 0" True
    def test_id_zero(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 0, True, "Security")

    # "make private" True, "reason < 5" True
    def test_private_short_reason(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "abc")

    # "make private" False
    def test_make_public(self):
        self.bug.private = True
        bug = BugTools.set_private(self.bugs, self.boss, 1, False, "")
        self.assertFalse(bug.private)

    # "not a manager" True
    def test_not_manager(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.sam, 1, True, "Security")

    # "not in bugs" True
    def test_bug_not_found(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 99, True, "Security")

    # "closed" True
    def test_closed(self):
        self.bug.status = "Closed"
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, True, "Security")

    # "already set" True
    def test_already_set(self):
        with self.assertRaises(ValueError):
            BugTools.set_private(self.bugs, self.boss, 1, False, "")

    # can_access_bug: "user is None" True
    def test_access_user_none(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, None, "view"))

    # "user is None" False, "not active" True
    def test_access_not_active(self):
        self.sam.active = False
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # "not view" True, "not comment" True
    def test_action_delete(self):
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "delete"))

    # "not view" True, "not comment" False
    def test_action_comment(self):
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "comment"))

    # "not view" False ("not comment" not checked)
    def test_action_view(self):
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # "manager" True
    def test_manager(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.boss, "view"))

    # "reporter" True
    def test_reporter(self):
        self.bug.private = True
        self.assertTrue(BugTools.can_access_bug(self.bug, self.tan, "view"))

    # "has assignee" True, "user is assignee" True
    def test_user_is_assignee(self):
        self.bug.private = True
        self.bug.assignee = "sam"
        self.assertTrue(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # "has assignee" True, "user is assignee" False
    def test_user_not_assignee(self):
        self.bug.private = True
        self.bug.assignee = "boss"
        self.assertFalse(BugTools.can_access_bug(self.bug, self.sam, "view"))

    # "has assignee" False
    def test_no_assignee(self):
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
