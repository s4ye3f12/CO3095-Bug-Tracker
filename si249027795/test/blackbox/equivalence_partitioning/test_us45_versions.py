import unittest

from source.bug_versioning import BugVersioning
from source.models import Bug, Project, User


class VersionTests(unittest.TestCase):
    """US45 equivalence classes for active, archived and invalid releases."""

    def setUp(self):
        self.project = Project("Demo", "sam")
        self.admin = User("sam", "", "admin")
        self.bugs = {}
        for name in ("Demo", "Other"):
            bug = Bug(name, "Title", "Details", name, "sam", "low", "low")
            bug.version = "1.0"
            self.bugs[name] = bug

    def change(self, *args):
        return BugVersioning.manage_affected_version(
            self.project, self.bugs, self.admin, *args)

    def test_rename_and_archive(self):
        self.change("add", "1.0")
        self.change("rename", "1.0", "1.0.1")
        self.assertEqual(self.bugs["Other"].version, "1.0")
        self.change("archive", "1.0.1")
        self.assertEqual(self.bugs["Demo"].version, "1.0.1")
        self.assertEqual(self.project.versions, [])
        self.assertEqual(self.project.archived_versions, ["1.0.1"])
        with self.assertRaises(ValueError):
            self.change("add", "1.0.1")

    def test_rejections_preserve_state(self):
        self.change("add", "1.0")
        for args in (("add", "1.0"), ("rename", "1.0", "bad"), ("archive", "2.0"),
                     ("rename", "1.0", "1.0"), ("delete", "1.0"), ("add", "1")):
            with self.subTest(args=args), self.assertRaises(ValueError):
                self.change(*args)
        self.assertEqual(self.project.versions, ["1.0"])
        self.assertEqual(self.bugs["Demo"].history, [])

    def test_non_admin(self):
        self.admin.role = "developer"
        with self.assertRaises(ValueError):
            self.change("add", "1.0")
