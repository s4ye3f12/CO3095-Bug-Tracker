# US33 - Manage projects and components
# Black-box technique: Category Partition

import unittest

from source.models import Bug, Project, User
from source.project_manager import ProjectManager


class TestProjectManagerCategoryPartition(unittest.TestCase):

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

    # frame 1 <error>, User role = not a manager
    def test_create_frame_1(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.dev, "Shop")

    # frame 2 <error>, Project name length = under 3
    def test_create_frame_2(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "A")

    # frame 3 <error>, Project name length = over 40
    def test_create_frame_3(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "A" * 50)

    # frame 4 <error>, Name already used = yes
    def test_create_frame_4(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "website")

    # frame 5, User role = project manager,
    # Project name length = 3 to 40, Name already used = no
    def test_create_frame_5(self):
        project = ProjectManager.create_project(
            self.projects, self.tan, "Mobile App")
        self.assertEqual(project.name, "Mobile App")

    # frame 6, User role = admin,
    # Project name length = 3 to 40, Name already used = no
    def test_create_frame_6(self):
        project = ProjectManager.create_project(
            self.projects, self.boss, "Mobile App")
        self.assertEqual(project.name, "Mobile App")

# manage_component

    # frame 1 <error>, User role = not a manager
    def test_component_frame_1(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.dev, "Website", "add", "Search")

    # frame 2 <error>,
    # User role = manager of another project
    def test_component_frame_2(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.sam, "Website", "add", "Search")

    # frame 3 <error>, Project = not found
    def test_component_frame_3(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Shop", "add", "Search")

    # frame 4 <error>, Component name = empty
    def test_component_frame_4(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "add", " ")

    # frame 5 <error>, Action = something else
    def test_component_frame_5(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "rename",
                "Login")

    # frame 6 <error>, Component already in project = yes
    def test_component_frame_6(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "add", "Login")

    # frame 7 <error>, Component to delete = not found
    def test_component_frame_7(self):
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "Search")

    # frame 8 <error>,
    # Component to delete = the only component
    def test_component_frame_8(self):
        self.projects["Website"].components = ["General"]
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "General")

    # frame 9 <error>, Component to delete = has open bugs
    def test_component_frame_9(self):
        self.bug.component = "Login"
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "Login")

    # frame 10, User role = manager of this project,
    # Project = exists, Component name = given, Action = add,
    # Component already in project = no
    def test_component_frame_10(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "add", "Search")
        self.assertIn("Search", components)

    # frame 11, User role = manager of this project,
    # Project = exists, Component name = given, Action = delete,
    # Component to delete = can be deleted
    def test_component_frame_11(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertNotIn("Login", components)

    # frame 12, User role = admin, Project = exists,
    # Component name = given, Action = add,
    # Component already in project = no
    def test_component_frame_12(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.boss, "Website", "add", "Search")
        self.assertIn("Search", components)

    # frame 13, User role = admin, Project = exists,
    # Component name = given, Action = delete,
    # Component to delete = can be deleted
    def test_component_frame_13(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.boss, "Website", "delete", "Login")
        self.assertNotIn("Login", components)


if __name__ == "__main__":
    unittest.main()
