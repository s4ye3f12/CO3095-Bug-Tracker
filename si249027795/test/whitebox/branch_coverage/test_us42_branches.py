import unittest

from source.bug_operations import BugOperations as Ops
from source.models import Bug, User


class AliasBranches(unittest.TestCase):
    """US42 branch tests for early returns, account and visibility checks."""

    def setUp(self):
        self.manager = User("sam", "", "project manager")
        self.bug = Bug("BUG-1", "Login", "Details", "Demo", "sam", "low", "low")
        self.bugs = {"BUG-1": self.bug}

    def test_account_guards(self):
        for attr, value in (("locked", True), ("active", False)):
            account = User("sam", "", "project manager")
            setattr(account, attr, value)
            with self.subTest(attr=attr):
                with self.assertRaises(ValueError):
                    Ops.manage_bug_alias(self.bugs, account, "BUG-1", "Login")
                with self.assertRaises(ValueError):
                    Ops.find_by_alias(self.bugs, account, "Login")

    def test_private_and_missing(self):
        self.bug.alias = "Login"
        self.bug.private = True
        for key in ("BUG-1", "BUG-2"):
            with self.assertRaises(ValueError):
                Ops.manage_bug_alias(self.bugs, self.manager, key, "New")
        with self.assertRaises(ValueError):
            Ops.find_by_alias(self.bugs, self.manager, "Login")
        self.assertEqual(self.bug.alias, "Login")

    def test_blank_lookup(self):
        with self.assertRaises(ValueError):
            Ops.find_by_alias(self.bugs, self.manager, "  ")
