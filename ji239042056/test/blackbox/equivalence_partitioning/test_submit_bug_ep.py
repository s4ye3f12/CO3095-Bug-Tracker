import unittest

from source.models import Project
from ji239042056.test.submit_bug_base import SubmitBugBase


# These make sure every input is tested with values that should work and values
# that should be rejected
class TestSubmitBugEquivalence(SubmitBugBase):
    """US11 - equivalence partitioning tests for submit_bug."""

    # Technique: equivalence partitioning - valid class for every input
    def test_valid_report_is_stored(self):
        bug = self.submit()
        self.assertIs(self.bugs[bug.bug_id], bug)
        self.assertEqual(bug.title, "Login button does nothing")
        self.assertEqual(bug.description,
                         "Clicking the login button has no effect")
        self.assertEqual(bug.project, "Website")
        self.assertEqual(bug.reporter, "jen")
        self.assertEqual(bug.severity, "high")
        self.assertEqual(bug.priority, "urgent")
        self.assertEqual(bug.component, "Login")
        self.assertEqual(bug.version, "1.2.3")
        self.assertEqual(bug.reproduction_steps,
                         "1. Open the site 2. Click login")
        self.assertEqual(bug.attachments,
                         [{"filename": "screen.png", "size": 2000}])
        self.assertEqual(bug.status, "Open")

    # Technique: equivalence partitioning - valid class, checking the history
    def test_history_entry_is_added(self):
        bug = self.submit()
        self.assertEqual(len(bug.history), 1)
        self.assertEqual(bug.history[0]["action"], "Bug submitted")
        self.assertEqual(bug.history[0]["user"], "jen")
        self.assertEqual(bug.history[0]["time"], bug.created_at)

    # Technique: equivalence partitioning - valid class for role
    def test_roles_that_can_submit(self):
        for role in ["tester", "developer", "project manager", "admin"]:
            with self.subTest(role=role):
                self.user.role = role
                bug = self.submit(title="Bug found by " + role)
                self.assertIn(bug.bug_id, self.bugs)

    # Technique: equivalence partitioning - invalid class for role
    def test_role_that_cannot_submit(self):
        self.user.role = "team member"
        self.assert_rejected("role cannot submit")

    # Technique: equivalence partitioning - invalid class for user
    def test_missing_user(self):
        self.assert_rejected("User not found", user=None)

    # Technique: equivalence partitioning - invalid class for account state
    def test_deactivated_user(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: equivalence partitioning - invalid class for account state
    def test_locked_user(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: equivalence partitioning - invalid class for project
    def test_missing_project(self):
        self.assert_rejected("Project not found", project=None)

    # Technique: equivalence partitioning - invalid class for description
    def test_blank_description(self):
        self.assert_rejected("Description is required", description="   ")

    # Technique: equivalence partitioning - invalid class for steps
    def test_blank_reproduction_steps(self):
        self.assert_rejected("Reproduction steps are required",
                             reproduction_steps="")

    # Technique: equivalence partitioning - valid class for severity
    def test_all_severities(self):
        for severity in ["low", "medium", "high", "critical"]:
            with self.subTest(severity=severity):
                bug = self.submit(title="Severity " + severity,
                                  severity=severity)
                self.assertEqual(bug.severity, severity)

    # Technique: equivalence partitioning - invalid class for severity
    def test_unknown_severity(self):
        self.assert_rejected("Severity is not valid", severity="urgent")

    # Technique: equivalence partitioning - valid class for priority
    def test_all_priorities(self):
        for priority in ["low", "medium", "high", "urgent"]:
            with self.subTest(priority=priority):
                bug = self.submit(title="Priority " + priority,
                                  priority=priority)
                self.assertEqual(bug.priority, priority)

    # Technique: equivalence partitioning - invalid class for priority
    def test_unknown_priority(self):
        self.assert_rejected("Priority is not valid", priority="critical")

    # Technique: equivalence partitioning - invalid class for component
    def test_component_not_in_project(self):
        self.assert_rejected("Component not found", component="Payments")

    # Technique: equivalence partitioning - valid class for version
    def test_version_formats_accepted(self):
        for version in ["", "1.2", "1.2.3", "10.20.30"]:
            with self.subTest(version=version):
                bug = self.submit(title="Version " + version, version=version)
                self.assertEqual(bug.version, version)

    # Technique: equivalence partitioning - invalid class for version
    def test_version_formats_rejected(self):
        for version in ["one", "v1.2", "1.2.x", "1.2 "]:
            with self.subTest(version=version):
                self.assert_rejected("Version must look like",
                                     version=version)

    # Technique: equivalence partitioning - valid class for file type
    def test_attachment_types_accepted(self):
        for name in ["a.png", "a.jpg", "a.jpeg", "a.pdf", "a.txt", "a.log",
                     "A.PNG"]:
            with self.subTest(name=name):
                files = [{"filename": name, "size": 10}]
                bug = self.submit(title="File " + str(len(self.bugs)),
                                  attachments=files)
                self.assertEqual(bug.attachments, files)

    # Technique: equivalence partitioning - invalid class for file type
    def test_attachment_types_rejected(self):
        for name in ["virus.exe", "png", "photo.png.exe"]:
            with self.subTest(name=name):
                files = [{"filename": name, "size": 10}]
                self.assert_rejected("type not allowed", attachments=files)

    # Technique: equivalence partitioning - invalid class for title
    def test_duplicate_title_same_project(self):
        self.submit()
        self.assert_rejected("already exists",
                             title=" LOGIN button does nothing ")

    # Technique: equivalence partitioning - valid class for title
    def test_same_title_in_other_project(self):
        self.submit()
        other = Project("Mobile app", "manager1")
        bug = self.submit(project=other, component="General")
        self.assertEqual(bug.project, "Mobile app")
        self.assertEqual(len(self.bugs), 2)


if __name__ == "__main__":
    unittest.main()
