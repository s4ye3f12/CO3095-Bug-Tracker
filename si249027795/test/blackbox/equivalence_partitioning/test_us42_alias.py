import unittest

from source.bug_operations import BugOperations as Ops
from source.models import Bug, User


class AliasTests(unittest.TestCase):
    """US42 equivalence partitions for valid, duplicate and forbidden aliases."""

    def setUp(self):
        self.manager = User("sam", "", "project manager")
        self.bugs = {key: Bug(key, key, "Details", "Demo", "sam", "low", "low")
                     for key in ("BUG-1", "BUG-2")}

    def test_assign_and_rename(self):
        bug = Ops.manage_bug_alias(self.bugs, self.manager, "BUG-1", " Login_1 ")
        self.assertEqual(bug.alias, "Login_1")
        Ops.manage_bug_alias(self.bugs, self.manager, "BUG-1", "Checkout")
        self.assertEqual(bug.history[-1]["old"], "Login_1")
        self.assertEqual(bug.revision, 2)
        reader = User("lee", "", "team member")
        self.assertIs(Ops.find_by_alias(self.bugs, reader, " CHECKOUT "), bug)
        with self.assertRaises(ValueError):
            Ops.find_by_alias(self.bugs, reader, "Login_1")

    def test_duplicate_is_atomic(self):
        Ops.manage_bug_alias(self.bugs, self.manager, "BUG-2", "Login")
        with self.assertRaises(ValueError):
            Ops.manage_bug_alias(self.bugs, self.manager, "BUG-1", "LOGIN")
        bug = self.bugs["BUG-1"]
        self.assertEqual((bug.alias, bug.history, bug.revision), (None, [], 0))

    def test_invalid_partitions(self):
        for value in (None, "", "   ", "Hi there", "BUG-999", "test!"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                Ops.manage_bug_alias(self.bugs, self.manager, "BUG-1", value)

    def test_only_manager_can_assign(self):
        with self.assertRaises(ValueError):
            Ops.manage_bug_alias(self.bugs, User("a", "", "tester"), "BUG-1", "Login")
