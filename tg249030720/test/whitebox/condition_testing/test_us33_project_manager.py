# US33 - Manage projects and components
# White-box technique: Condition Testing

import unittest

from source.models import Bug, Project, User
from source.project_manager import ProjectManager


class TestProjectManagerConditionTesting(unittest.TestCase):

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

    # "length < 3" True
    def test_length_under_3(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "A")

    # "length < 3" False, "length > 40" True
    def test_length_over_40(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "A" * 50)

    # "length < 3" False, "length > 40" False
    def test_length_ok(self):
        project = ProjectManager.create_project(
            self.projects, self.tan, "Mobile App")
        self.assertEqual(project.name, "Mobile App")

    # "role is not admin" True, "not a manager of project" True
    def test_not_admin_not_manager(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.sam, "Website", "add", "Search")

    # "role is not admin" True, "not a manager of project" False
    def test_not_admin_manager(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "add", "Search")
        self.assertIn("Search", components)

    # "role is not admin" False
    def test_admin(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.boss, "Website", "add", "Search")
        self.assertIn("Search", components)

    # "bug in this project" True, "bug in this component" True
    def test_bug_project_and_component(self):
        self.bug.component = "Login"
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "Login")

    # "bug in this project" True, "bug in this component" False
    def test_bug_project_not_component(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertNotIn("Login", components)

    # "bug in this project" False
    def test_bug_other_project(self):
        self.bug.project = "Shop"
        self.bug.component = "Login"
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertNotIn("Login", components)

    # "bug is open" False
    def test_bug_closed(self):
        self.bug.component = "Login"
        self.bug.status = "Closed"
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertNotIn("Login", components)

    # create_project: "role not a manager" True
    def test_create_not_manager(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.dev, "Shop")

    # "name matches" True
    def test_name_matches(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "website")

    # manage_component: "role not a manager" True
    def test_component_not_manager(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.dev, "Website", "add", "Search")

    # "project not found" True
    def test_project_not_found(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Shop", "add", "Search")

    # "component empty" True
    def test_empty_component(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "add", " ")

    # "already exists" True
    def test_add_existing(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "add", "Login")

    # "not found" True
    def test_delete_not_found(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "Search")

    # "only one component" True
    def test_only_one(self):
        self.projects["Website"].components = ["General"]
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "General")

    # "action is add" False, "action is delete" False
    def test_wrong_action(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "rename",
                "Login")


if __name__ == "__main__":
    unittest.main()
