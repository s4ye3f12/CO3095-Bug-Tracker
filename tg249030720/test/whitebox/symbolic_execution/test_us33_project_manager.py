# US33 - Manage projects and components
# White-box technique: Symbolic Execution

import unittest

from source.models import Bug, Project, User
from source.project_manager import ProjectManager


class TestProjectManagerSymbolic(unittest.TestCase):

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

    # path 1: role not a manager
    def test_create_path_1(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.dev, "Shop")

    # path 2: manager AND bad name length
    def test_create_path_2(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "A")

    # path 3: length ok AND name already used
    def test_create_path_3(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "website")

    # path 4: length ok AND name not used
    def test_create_path_4(self):
        project = ProjectManager.create_project(
            self.projects, self.tan, "Mobile App")
        self.assertEqual(project.name, "Mobile App")

# manage_component

    # path 1: role not a manager
    def test_component_path_1(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.dev, "Website", "add", "Search")

    # path 2: manager AND project not found
    def test_component_path_2(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Shop", "add", "Search")

    # path 3: project found AND not admin AND not a manager of the project
    def test_component_path_3(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.sam, "Website", "add", "Search")

    # path 4: allowed AND component empty
    def test_component_path_4(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "add", " ")

    # path 5: component given AND add AND already exists
    def test_component_path_5(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "add", "Login")

    # path 6: add AND not already there
    def test_component_path_6(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "add", "Search")
        self.assertIn("Search", components)

    # path 7: delete AND component not found
    def test_component_path_7(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "Search")

    # path 8: delete AND found AND only one component
    def test_component_path_8(self):
        self.projects["Website"].components = ["General"]
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "General")

    # path 9: more than one component AND open bug
    def test_component_path_9(self):
        self.bug.component = "Login"
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "Login")

    # path 10: more than one component AND no open bug
    def test_component_path_10(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertNotIn("Login", components)

    # path 11: action not add AND not delete
    def test_component_path_11(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "rename",
                "Login")


if __name__ == "__main__":
    unittest.main()
