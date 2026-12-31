# US33 - Manage projects and components
# Black-box technique: Equivalence Partitioning

import unittest

from source.models import Bug, Project, User
from source.project_manager import ProjectManager


class TestProjectManagerEquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.tan = User("tan", "hash", "project manager")
        self.sam = User("sam", "hash", "project manager")
        self.dev = User("dev", "hash", "developer")
        self.boss = User("boss", "hash", "admin")
        website = Project("Website", "tan")
        website.components.append("Login")
        self.projects = {"Website": website}
        self.bug = Bug(1, "Crash", "Page crashes", "Website", "dev",
                       "high", "high")
        self.bugs = {1: self.bug}

    # create_project

    # valid: a project manager creates a new project
    def test_create_valid(self):
        project = ProjectManager.create_project(
            self.projects, self.tan, "Mobile App")
        self.assertEqual(project.name, "Mobile App")

    # invalid: user is not a project manager
    def test_create_not_manager(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.dev, "Shop")

    # invalid: name too short
    def test_create_name_too_short(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "A")

    # invalid: name too long
    def test_create_name_too_long(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "A" * 50)

    # invalid: name already used
    def test_create_name_used(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "website")

    # manage_component

    # valid: add a new component
    def test_add_valid(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "add", "Search")
        self.assertIn("Search", components)

    # valid: delete a component
    def test_delete_valid(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertNotIn("Login", components)

    # invalid: user is not a project manager
    def test_component_not_manager(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.dev, "Website", "add", "Search")

    # invalid: project does not exist
    def test_project_not_found(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Shop", "add", "Search")

    # invalid: not a manager of this project
    def test_not_this_project(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.sam, "Website", "add", "Search")

    # invalid: empty component name
    def test_empty_component(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "add", " ")

    # invalid: component already exists
    def test_add_existing(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "add", "Login")

    # invalid: component to delete not found
    def test_delete_not_found(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "Search")

    # invalid: deleting the only component
    def test_delete_only_component(self):
        self.projects["Website"].components = ["General"]
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "General")

    # invalid: component still has open bugs
    def test_delete_open_bugs(self):
        self.bug.component = "Login"
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "Login")

    # invalid: action is not add or delete
    def test_wrong_action(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "rename",
                "Login")


if __name__ == "__main__":
    unittest.main()
