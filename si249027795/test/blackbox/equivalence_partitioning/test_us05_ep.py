import unittest

from source.bug_operations import BugOperations
from source.models import Bug, Project, User


class TestUS05(unittest.TestCase):
    """US-05 tests using equivalence partitioning."""

    def setUp(self):
        self.user = User("sam", "", "team member")
        self.project = Project("Demo", "sam")
        self.bug = Bug("BUG-1", "Login", "Details", "Demo", "alex", "low", "low")
        self.bug.reproduction_steps = "Click login"
        self.bugs = {"BUG-1": self.bug}
        self.run_story = BugOperations.bulk_edit_bugs

    def test_update_two_records(self):
        self.bugs["B"] = Bug("B", "Other", "text", "Demo", "a", "low", "low")
        result = self.run_story(self.bugs, self.user, ["BUG-1", "B"],
                                {"severity": "critical", "priority": "urgent"})
        self.assertEqual(result, ["BUG-1", "B"])
        self.assertEqual(self.bugs["B"].priority, "urgent")
        self.assertEqual(self.bug.history[0]["old"]["severity"], "low")

    def test_reject_entire_batch(self):
        for ids in ([], ["BUG-1", "missing"], ["BUG-1", "BUG-1"]):
            with self.subTest(ids=ids), self.assertRaises(ValueError):
                self.run_story(self.bugs, self.user, ids, {"severity": "high"})
        self.assertEqual((self.bug.severity, self.bug.revision), ("low", 0))

    def test_invalid_fields(self):
        for change in ({}, {"status": "Closed"}, {"severity": "urgent"}):
            with self.assertRaises(ValueError):
                self.run_story(self.bugs, self.user, ["BUG-1"], change)

    def test_mixed_projects_do_not_partially_update(self):
        self.bugs["B"] = Bug("B", "Other", "text", "Elsewhere", "a", "low", "low")
        with self.assertRaises(ValueError):
            self.run_story(self.bugs, self.user, ["BUG-1", "B"], {"priority": "high"})
        for bug in self.bugs.values():
            self.assertEqual((bug.priority, bug.history, bug.revision), ("low", [], 0))

    def test_locked_member_cannot_edit(self):
        self.user.locked = True
        with self.assertRaises(ValueError):
            self.run_story(self.bugs, self.user, ["BUG-1"], {"priority": "high"})
        self.assertEqual(self.bug.priority, "low")
