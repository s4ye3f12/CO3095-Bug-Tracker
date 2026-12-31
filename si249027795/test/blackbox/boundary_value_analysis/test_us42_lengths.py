import unittest

from source.bug_operations import BugOperations
from source.models import Bug, User


class AliasLengthTests(unittest.TestCase):
    def test_length_limits(self):
        # US42 BVA, on and immediately either side of both limits.
        manager = User("sam", "", "project manager")
        for length in (2, 3, 4, 29, 30, 31):
            with self.subTest(length=length):
                bug = Bug("BUG-1", "Login", "Details", "Demo", "sam", "low", "low")
                args = ({"BUG-1": bug}, manager, "BUG-1", "a" * length)
                if length in (2, 31):
                    with self.assertRaises(ValueError):
                        BugOperations.manage_bug_alias(*args)
                    self.assertIsNone(bug.alias)
                else:
                    BugOperations.manage_bug_alias(*args)
                    self.assertEqual(bug.alias, "a" * length)
