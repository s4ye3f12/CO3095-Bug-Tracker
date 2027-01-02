# US39 - Merge duplicate bugs
# White-box technique: Loop Testing

import unittest

from source.bug_tools import BugTools
from source.models import Bug, Comment, User


class TestBugToolsLoopTesting(unittest.TestCase):

    def setUp(self):
        self.boss = User("boss", "hash", "project manager")
        self.sam = User("sam", "hash", "developer")
        self.original = Bug(1, "Crash", "Page crashes", "Website", "tan",
                            "low", "low")
        self.duplicate = Bug(2, "Crash again", "Same crash", "Website",
                             "sam", "high", "urgent")
        self.bugs = {1: self.original, 2: self.duplicate}

# Comments loops 
     # 0 passes
    def test_comments_zero_passes(self):
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(len(bug.comments), 0)

     # 1 pass
    def test_comments_one_pass(self):
        self.duplicate.comments.append(Comment(1, "sam", "Also on Chrome"))
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(len(bug.comments), 1)

     # 2 passes
    def test_comments_two_passes(self):
        for number in range(1, 3):
            self.duplicate.comments.append(Comment(number, "sam", "Same"))
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(len(bug.comments), 2)

     # 5 passes
    def test_comments_five_passes(self):
        for number in range(1, 6):
            self.duplicate.comments.append(Comment(number, "sam", "Same"))
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(len(bug.comments), 5)
    
# watchers loops

     # 0 passes
    def test_watchers_zero_passes(self):
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.watchers, [])

     # 1 pass
    def test_watchers_one_pass(self):
        self.duplicate.watchers.append("sam")
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(bug.watchers, ["sam"])

     # 2 passes
    def test_watchers_two_passes(self):
        self.duplicate.watchers = ["sam", "tan"]
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(len(bug.watchers), 2)

     # 5 passes
    def test_watchers_five_passes(self):
        self.duplicate.watchers = ["sam", "tan", "boss", "dev", "amy"]
        bug = BugTools.merge_bugs(self.bugs, self.boss, 2, 1)
        self.assertEqual(len(bug.watchers), 5)


if __name__ == "__main__":
    unittest.main()
