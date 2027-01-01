# US33 - Manage projects and components
# White-box technique: Loop Testing

import unittest

from source.models import Bug, Project, User
from source.project_manager import ProjectManager


class TestProjectManagerLoopTesting(unittest.TestCase):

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

#projects loop

    # 0 passes: no projects yet
    def test_projects_zero_passes(self):
        self.projects = {}
        project = ProjectManager.create_project(
            self.projects, self.tan, "Mobile App")
        self.assertEqual(project.name, "Mobile App")

    # 1 pass
    def test_projects_one_pass(self):
        project = ProjectManager.create_project(
            self.projects, self.tan, "Mobile App")
        self.assertEqual(project.name, "Mobile App")

    # 2 passes
    def test_projects_two_passes(self):
        self.projects["Shop"] = Project("Shop", "tan")
        project = ProjectManager.create_project(
            self.projects, self.tan, "Mobile App")
        self.assertEqual(project.name, "Mobile App")

    # 5 passes
    def test_projects_five_passes(self):
        for name in ["Shop", "Blog", "Forum", "Wiki"]:
            self.projects[name] = Project(name, "tan")
        project = ProjectManager.create_project(
            self.projects, self.tan, "Mobile App")
        self.assertEqual(project.name, "Mobile App")

# Bugs loop

    # 0 passes: no bugs
    def test_bugs_zero_passes(self):
        self.bugs = {}
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertNotIn("Login", components)

    # 1 pass
    def test_bugs_one_pass(self):
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertNotIn("Login", components)

    # 2 passes
    def test_bugs_two_passes(self):
        self.bugs[2] = self.bug
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertNotIn("Login", components)

    # 5 passes
    def test_bugs_five_passes(self):
        for number in range(2, 6):
            self.bugs[number] = self.bug
        components = ProjectManager.manage_component(
            self.projects, self.bugs, self.tan, "Website", "delete", "Login")
        self.assertNotIn("Login", components)


if __name__ == "__main__":
    unittest.main()
