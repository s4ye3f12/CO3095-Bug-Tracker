import unittest

from source.bug_evidence import BugEvidence as Evidence
from source.models import Bug, User


class AttemptTests(unittest.TestCase):
    """US50 equivalence classes for outcomes, environments and user roles."""

    def setUp(self):
        self.bug = Bug("BUG-1", "Login", "Details", "Demo", "sam", "low", "low")
        self.tester = User("sam", "", "tester")
        self.dev = User("alex", "", "developer")

    def test_grouped_totals(self):
        self.assertEqual(Evidence.reproduction_summary(self.bug, self.dev), {})
        for args in ((" Linux ", "1.0", True), ("linux", "1.0", False),
                     ("Linux", "1.1", True), ("Windows", "1.0", False)):
            Evidence.record_reproduction_attempt(self.bug, self.tester, *args)
        self.assertEqual(Evidence.reproduction_summary(self.bug, self.dev), {
            ("linux", "1.0"): {"attempts": 2, "reproduced": 1},
            ("linux", "1.1"): {"attempts": 1, "reproduced": 1},
            ("windows", "1.0"): {"attempts": 1, "reproduced": 0}})
        self.assertEqual(self.bug.revision, 4)

    def test_bad_inputs(self):
        for args in (("", "1.0", True), ("Mac", "bad", False),
                     ("Mac", "1.0", 1), ("Mac", "1.0", True, None)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                Evidence.record_reproduction_attempt(self.bug, self.tester, *args)
        self.assertEqual(self.bug.reproduction_attempts, [])
        self.assertEqual(self.bug.history, [])

    def test_developer_cannot_record(self):
        with self.assertRaises(ValueError):
            Evidence.record_reproduction_attempt(self.bug, self.dev, "Mac", "1.0", True)

    def test_private_report(self):
        self.bug.private = True
        with self.assertRaises(ValueError):
            Evidence.reproduction_summary(self.bug, self.dev)
