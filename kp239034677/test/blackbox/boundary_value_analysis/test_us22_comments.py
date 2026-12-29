# US22 - Black-box testing: Boundary Value Analysis
# Tool: unittest (run with coverage)
# Comment length limit is 500 characters and the edit window is 0-15
# minutes, so we test just below, on and just above each boundary.
import unittest

from source.models import Bug, User
from source.us22_comments import CommentManager


class TestUS22BoundaryValueAnalysis(unittest.TestCase):

    def setUp(self):
        self.users = {
            "admin1": User("admin1", "hash", "admin"),
        }
        self.cm = CommentManager(self.users)
        self.bug = Bug(1, "Crash", "App crashes", "Proj", "admin1", "high",
                       "high")
        self.comment = self.cm.add_comment(self.bug, "admin1", "Hello")

    # Length 1 (minimum) -> accepted
    def test_length_1(self):
        self.assertEqual("a", self.cm.add_comment(self.bug, "admin1",
                                                  "a").text)

    # Length 500 (maximum) -> accepted
    def test_length_500(self):
        self.assertEqual(500, len(self.cm.add_comment(self.bug, "admin1",
                                                      "a" * 500).text))

    # Length 501 (just above maximum) -> rejected
    def test_length_501(self):
        with self.assertRaises(Exception):
            self.cm.add_comment(self.bug, "admin1", "a" * 501)

    # Edit at -1 minutes (just below minimum) -> rejected
    def test_edit_minus_1_minutes(self):
        with self.assertRaises(Exception):
            self.cm.edit_comment(self.bug, self.comment.comment_id,
                                 "admin1", "Hi", -1)

    # Edit at 0 minutes (minimum) -> accepted
    def test_edit_0_minutes(self):
        self.assertTrue(self.cm.edit_comment(self.bug,
                                             self.comment.comment_id,
                                             "admin1", "Hi", 0))

    # Edit at 15 minutes (maximum) -> accepted
    def test_edit_15_minutes(self):
        self.assertTrue(self.cm.edit_comment(self.bug,
                                             self.comment.comment_id,
                                             "admin1", "Hi", 15))

    # Edit at 16 minutes (just above maximum) -> rejected
    def test_edit_16_minutes(self):
        with self.assertRaises(Exception):
            self.cm.edit_comment(self.bug, self.comment.comment_id,
                                 "admin1", "Hi", 16)


if __name__ == '__main__':
    unittest.main()
