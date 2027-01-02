# US35 - Private bugs
# White-box technique: Loop Testing

import unittest

from source.bug_tools import BugTools
from source.models import Bug, User


class TestBugToolsLoopTesting(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.tan = User("tan", "hash", "tester")
        self.sam = User("sam", "hash", "developer")
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "tan",
                       "high", "high")
        self.bugs = {1: self.bug}

    # 0 passes: no bugs
    def test_zero_passes(self):
        self.assertEqual(BugTools.visible_bugs({}, self.sam), [])

    # 1 pass
    def test_one_pass(self):
        result = BugTools.visible_bugs(self.bugs, self.sam)
        self.assertEqual(len(result), 1)

    # 2 passes
    def test_two_passes(self):
        self.bugs[2] = self.bug
        result = BugTools.visible_bugs(self.bugs, self.sam)
        self.assertEqual(len(result), 2)

    # 5 passes
    def test_five_passes(self):
        for number in range(2, 6):
            self.bugs[number] = self.bug
        result = BugTools.visible_bugs(self.bugs, self.sam)
        self.assertEqual(len(result), 5)


if __name__ == "__main__":
    unittest.main()
