# US33 - Manage projects and components
# White-box technique: Branch Coverage

import unittest

from source.models import Bug, Project, User
from source.project_manager import ProjectManager


class TestProjectManagerBranchCoverage(unittest.TestCase):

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

#create_project

    # "role not a manager" True
    def test_create_role_true(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.dev, "Shop")

    # "bad name length" True
    def test_create_length_true(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "A")

    # "name matches" True
    def test_create_name_match_true(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "website")

    # every check False, loop ends with no match
    def test_create_all_false(self):
        project = ProjectManager.create_project(
            self.projects, self.tan, "Mobile App")
        self.assertEqual(project.name, "Mobile App")

#not create_project from here

    # manage_component: "role not a manager" True
    def test_component_role_true(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.dev, "Website", "add", "Search")

    # "project not found" True
    def test_project_not_found_true(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Shop", "add", "Search")

    # "not a manager of this project" True
    def test_not_this_project_true(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.sam, "Website", "add", "Search")

    # "component empty" True
    def test_empty_true(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "add", " ")

    # "action is add" True, "already exists" True
    def test_add_exists_true(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "add", "Login")

    # "action is add" True, "already exists" False
    def test_add_exists_false(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "add", "Search")
        self.assertIn("Search", components)

    # "action is delete" True, "not found" True
    def test_delete_not_found_true(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "Search")

    # "only one component" True
    def test_only_one_true(self):
        self.projects["Website"].components = ["General"]
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "General")

    # "bug in this component" True, "bug is open" True
    def test_open_bug_true(self):
        self.bug.component = "Login"
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "Login")

    # "bug in this component" True, "bug is open" False
    def test_open_bug_false(self):
        self.bug.component = "Login"
        self.bug.status = "Closed"
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertNotIn("Login", components)

    # "bug in this component" False
    def test_bug_in_component_false(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertNotIn("Login", components)

    # "action is add" False, "action is delete" False
    def test_wrong_action(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "rename",
                "Login")


if __name__ == "__main__":
    unittest.main()
