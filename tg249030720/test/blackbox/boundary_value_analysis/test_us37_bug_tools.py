# US37 - Tag bugs
# Black-box technique: Boundary Value Analysis

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsBoundaryValues(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "team member")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bug.tags = ["ui"]

    # Tag length 1: just below the minimum
    def test_tag_length_1(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "a")

    # Tag length 2: minimum
    def test_tag_length_2(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "add", "ab")
        self.assertIn("ab", tags)

    # Tag length 3: just above the minimum
    def test_tag_length_3(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "add", "abc")
        self.assertIn("abc", tags)

    # Tag length 19: just below the maximum
    def test_tag_length_19(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "add", "a" * 19)
        self.assertIn("a" * 19, tags)

    # Tag length 20: maximum
    def test_tag_length_20(self):
        tags = BugTools.manage_tag(self.bug, self.tan, "add", "a" * 20)
        self.assertIn("a" * 20, tags)

    # Tag length 21: just above the maximum
    def test_tag_length_21(self):
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "a" * 21)

    # 4 tags: one more can be added
    def test_4_tags(self):
        self.bug.tags = ["ui", "login", "crash", "mobile"]
        tags = BugTools.manage_tag(self.bug, self.tan, "add", "slow")
        self.assertEqual(len(tags), 5)

    # 5 tags: the maximum
    def test_5_tags(self):
        self.bug.tags = ["ui", "login", "crash", "mobile", "urgent"]
        with self.assertRaises(ValueError):
            BugTools.manage_tag(self.bug, self.tan, "add", "slow")


if __name__ == "__main__":
    unittest.main()
