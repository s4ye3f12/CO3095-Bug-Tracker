# US33 - Manage projects and components
# Black-box technique: Boundary Value Analysis

import unittest

from source.models import Bug, Project, User
from source.project_manager import ProjectManager


class TestProjectManagerBoundaryValues(unittest.TestCase):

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

    # Name length 4: just below the minimum
    def test_name_length_4(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "Abcd")

    # Name length 5: minimum
    def test_name_length_5(self):
        project = ProjectManager.create_project(
            self.projects, self.tan, "Abcde"
        )
        self.assertEqual(project.name, "Abcde")

    # Name length 6: just above the minimum
    def test_name_length_6(self):
        project = ProjectManager.create_project(
            self.projects, self.tan, "Abcdef"
        )
        self.assertEqual(project.name, "Abcdef")

    # Name length 39: just below the maximum
    def test_name_length_39(self):
        project = ProjectManager.create_project(
            self.projects, self.tan, "A" * 39)
        self.assertEqual(project.name, "A" * 39)

    # Name length 40: maximum
    def test_name_length_40(self):
        project = ProjectManager.create_project(
            self.projects, self.tan, "A" * 40)
        self.assertEqual(project.name, "A" * 40)

    # Name length 41: just above the maximum
    def test_name_length_41(self):
        with self.assertRaises(ValueError):
            ProjectManager.create_project(self.projects, self.tan, "A" * 41)

    # 1 component: the last one cannot be deleted
    def test_delete_with_1_component(self):
        self.projects["Website"].components = ["General"]
        with self.assertRaises(ValueError):
            ProjectManager.manage_component(
                self.projects, self.bugs, self.tan, "Website", "delete",
                "General")

    # 2 components: one can be deleted
    def test_delete_with_2_components(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertEqual(components, ["General"])


if __name__ == "__main__":
    unittest.main()
