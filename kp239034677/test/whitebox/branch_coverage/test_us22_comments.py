# US22 - White-box testing: Branch Coverage
# Tool: unittest + coverage (coverage run --branch)
# Each test makes one branch of add_comment, edit_comment or
# extract_mentions go its true or false way.
import unittest

from source.models import Bug, User
from source.us22_comments import CommentManager


class TestUS22BranchCoverage(unittest.TestCase):

    def setUp(self):
        self.users = {
            "admin1": User("admin1", "hash", "admin"),
            "dev1": User("dev1", "hash", "developer"),
            "dev2": User("dev2", "hash", "developer"),
            "pm1": User("pm1", "hash", "project manager"),
        }
        self.cm = CommentManager(self.users)
        self.bug = Bug(1, "Crash", "App crashes", "Proj", "dev1", "high",
                       "high")

    # add_comment
    def test_bug_none(self):
        with self.assertRaises(Exception):
            self.cm.add_comment(None, "dev1", "Hello")

    def test_closed_bug(self):
        self.bug.status = "Closed"
        with self.assertRaises(Exception):
            self.cm.add_comment(self.bug, "dev1", "Hello")

    def test_unknown_user(self):
        with self.assertRaises(Exception):
            self.cm.add_comment(self.bug, "ghost", "Hello")

    def test_inactive_user(self):
        self.users["dev2"].active = False
        with self.assertRaises(Exception):
            self.cm.add_comment(self.bug, "dev2", "Hello")

    def test_text_none(self):
        with self.assertRaises(Exception):
            self.cm.add_comment(self.bug, "dev1", None)

    def test_text_too_long(self):
        with self.assertRaises(Exception):
            self.cm.add_comment(self.bug, "dev1", "a" * 501)

    def test_private_bug_reporter(self):
        self.bug.private = True
        self.assertIsNotNone(self.cm.add_comment(self.bug, "dev1", "Hi"))

    def test_private_bug_assignee(self):
        self.bug.private = True
        self.bug.assignee = "dev2"
        self.assertIsNotNone(self.cm.add_comment(self.bug, "dev2", "Hi"))

    def test_private_bug_project_manager(self):
        self.bug.private = True
        self.assertIsNotNone(self.cm.add_comment(self.bug, "pm1", "Hi"))

    def test_private_bug_not_allowed(self):
        self.bug.private = True
        with self.assertRaises(Exception):
            self.cm.add_comment(self.bug, "dev2", "Hi")

    def test_comment_ids_count_up(self):
        self.cm.add_comment(self.bug, "dev1", "First")
        second = self.cm.add_comment(self.bug, "dev1", "Second")
        self.assertEqual("1-C2", second.comment_id)

    def test_mention_added_as_watcher(self):
        self.cm.add_comment(self.bug, "dev1", "@dev2 can you check?")
        self.assertEqual(["dev2"], self.bug.watchers)

    def test_mention_already_watching(self):
        self.bug.watchers.append("dev2")
        self.cm.add_comment(self.bug, "dev1", "@dev2 again")
        self.assertEqual(["dev2"], self.bug.watchers)

    # edit_comment
    def test_edit_missing_comment(self):
        with self.assertRaises(Exception):
            self.cm.edit_comment(self.bug, "1-C9", "dev1", "Hi", 1)

    def test_edit_by_other_user(self):
        comment = self.cm.add_comment(self.bug, "dev1", "Hello")
        with self.assertRaises(Exception):
            self.cm.edit_comment(self.bug, comment.comment_id, "dev2",
                                 "Hi", 1)

    def test_edit_negative_time(self):
        comment = self.cm.add_comment(self.bug, "dev1", "Hello")
        with self.assertRaises(Exception):
            self.cm.edit_comment(self.bug, comment.comment_id, "dev1",
                                 "Hi", -1)

    def test_edit_after_window(self):
        comment = self.cm.add_comment(self.bug, "dev1", "Hello")
        with self.assertRaises(Exception):
            self.cm.edit_comment(self.bug, comment.comment_id, "dev1",
                                 "Hi", 20)

    def test_edit_finds_second_comment(self):
        self.cm.add_comment(self.bug, "dev1", "First")
        second = self.cm.add_comment(self.bug, "dev1", "Second")
        self.cm.edit_comment(self.bug, second.comment_id, "dev1", "New", 1)
        self.assertEqual("New", second.text)
        self.assertTrue(second.edited)

    def test_edit_empty_text(self):
        comment = self.cm.add_comment(self.bug, "dev1", "Hello")
        with self.assertRaises(Exception):
            self.cm.edit_comment(self.bug, comment.comment_id, "dev1",
                                 None, 1)

    def test_edit_text_too_long(self):
        comment = self.cm.add_comment(self.bug, "dev1", "Hello")
        with self.assertRaises(Exception):
            self.cm.edit_comment(self.bug, comment.comment_id, "dev1",
                                 "a" * 501, 1)

    # extract_mentions
    def test_mention_just_at_sign(self):
        self.assertEqual([], self.cm.extract_mentions("email me @ home"))

    def test_mention_with_punctuation(self):
        self.assertEqual(["dev1"], self.cm.extract_mentions("thanks @dev1!"))

    def test_mention_inactive_user(self):
        self.users["dev2"].active = False
        self.assertEqual([], self.cm.extract_mentions("@dev2 hi"))

    def test_mention_duplicate(self):
        self.assertEqual(["dev1"],
                         self.cm.extract_mentions("@dev1 and @dev1"))


if __name__ == '__main__':
    unittest.main()
