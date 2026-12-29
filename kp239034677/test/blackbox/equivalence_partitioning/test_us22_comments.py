# US22 - Black-box testing: Equivalence Partitioning
# Tool: unittest (run with coverage)
# Each test picks one value from a valid or invalid partition of the inputs.
import unittest

from source.models import Bug, User
from source.us22_comments import CommentManager


class TestUS22EquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.users = {
            "admin1": User("admin1", "hash", "admin"),
            "dev1": User("dev1", "hash", "developer"),
        }
        self.cm = CommentManager(self.users)
        self.bug = Bug(1, "Crash", "App crashes", "Proj", "dev1", "high",
                       "high")

    # Valid partition: open bug, active user, normal text
    def test_valid_comment(self):
        comment = self.cm.add_comment(self.bug, "dev1", "Looking into it")
        self.assertEqual("Looking into it", comment.text)

    # Invalid partition: closed bug
    def test_closed_bug(self):
        self.bug.status = "Closed"
        with self.assertRaises(Exception):
            self.cm.add_comment(self.bug, "dev1", "Hello")

    # Invalid partition: unknown user
    def test_unknown_user(self):
        with self.assertRaises(Exception):
            self.cm.add_comment(self.bug, "ghost", "Hello")

    # Invalid partition: empty text
    def test_empty_text(self):
        with self.assertRaises(Exception):
            self.cm.add_comment(self.bug, "dev1", "   ")

    # Valid partition: edit within the time window by the author
    def test_valid_edit(self):
        comment = self.cm.add_comment(self.bug, "dev1", "Hello")
        self.assertTrue(self.cm.edit_comment(self.bug, comment.comment_id,
                                             "dev1", "Hi", 5))

    # Invalid partition: edit by someone else
    def test_edit_by_other_user(self):
        comment = self.cm.add_comment(self.bug, "dev1", "Hello")
        with self.assertRaises(Exception):
            self.cm.edit_comment(self.bug, comment.comment_id, "admin1",
                                 "Hi", 5)

    # Valid partition: mention of a real user
    def test_mention_real_user(self):
        self.assertEqual(["admin1"],
                         self.cm.extract_mentions("ping @admin1"))

    # Invalid partition: mention of a user who does not exist
    def test_mention_unknown_user(self):
        self.assertEqual([], self.cm.extract_mentions("ping @ghost"))


if __name__ == '__main__':
    unittest.main()
