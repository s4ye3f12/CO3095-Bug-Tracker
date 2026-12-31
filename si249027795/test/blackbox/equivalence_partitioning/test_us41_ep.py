import unittest

from source.bug_operations import BugOperations
from source.models import Bug, Project, User


class TestUS41(unittest.TestCase):
    """US-41 tests using equivalence partitioning."""

    def setUp(self):
        self.user = User("sam", "", "tester")
        self.project = Project("Demo", "sam")
        self.bug = Bug("BUG-1", "Login", "Details", "Demo", "alex", "low", "low")
        self.bug.reproduction_steps = "Click login"
        self.bugs = {"BUG-1": self.bug}
        self.run_story = BugOperations.clone_bug

    def test_copy_selected_fields_only(self):
        self.bug.severity = "critical"
        self.bug.priority = "urgent"
        self.bug.comments.append("old")
        clone = self.run_story(self.bugs, self.user, "BUG-1", self.project, "Related",
                               ["description", "reproduction_steps", "severity"])
        self.assertEqual((clone.severity, clone.priority), ("critical", "low"))
        self.assertNotEqual(clone.bug_id, self.bug.bug_id)
        self.assertEqual((clone.reporter, clone.comments), ("sam", []))
        self.assertEqual(clone.reproduction_steps, "Click login")

    def test_reject_unapproved_fields(self):
        for fields in ([], ["description"], ["description", "reproduction_steps", "votes"]):
            with self.assertRaises(ValueError):
                self.run_story(self.bugs, self.user, "BUG-1", self.project, "Other", fields)
        self.assertEqual(len(self.bugs), 1)

    def test_clone_does_not_reuse_archived_version(self):
        self.bug.version = "2.0"
        self.project.archived_versions.append("2.0")
        with self.assertRaises(ValueError):
            self.run_story(self.bugs, self.user, "BUG-1", self.project, "Related",
                           ["description", "reproduction_steps", "version"])
        self.assertEqual(len(self.bugs), 1)

    def test_clone_only_steps_and_supply_fresh_description(self):
        clone = self.run_story(self.bugs, self.user, "BUG-1", self.project, "Related",
                               ["reproduction_steps"], description="A new symptom")
        self.assertEqual(clone.description, "A new symptom")
        self.assertEqual(clone.reproduction_steps, "Click login")
        self.assertEqual(self.bug.description, "Details")
