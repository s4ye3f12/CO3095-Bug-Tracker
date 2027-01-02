import unittest

from source.bug_workflow import BugWorkflow
from source.models import Project
from ji239042056.test.submit_bug_base import SubmitBugBase


# I made these so every if and loop in submit_bug gets run
class TestSubmitBugBranches(SubmitBugBase):
    """US11 - branch coverage tests for submit_bug."""

    # Technique: branch coverage - 'user is None' is true
    def test_user_is_none(self):
        self.assert_rejected("User not found", user=None)

    # Technique: branch coverage - 'not user.active' is true
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: branch coverage - 'user.locked' is true
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: branch coverage - 'user.role not in SUBMIT_ROLES' is true
    def test_role_not_allowed(self):
        self.user.role = "guest"
        self.assert_rejected("role cannot submit")

    # Technique: branch coverage - 'project is None' is true
    def test_project_is_none(self):
        self.assert_rejected("Project not found", project=None)

    # Technique: branch coverage - blank title is true (None)
    def test_title_is_none(self):
        self.assert_rejected("Title is required", title=None)

    # Technique: branch coverage - title length check is true
    def test_title_too_long(self):
        self.assert_rejected("100 characters or fewer", title="a" * 150)

    # Technique: branch coverage - blank description is true (None)
    def test_description_is_none(self):
        self.assert_rejected("Description is required", description=None)

    # Technique: branch coverage - blank steps is true (None)
    def test_steps_are_none(self):
        self.assert_rejected("Reproduction steps are required",
                             reproduction_steps=None)

    # Technique: branch coverage - severity check is true
    def test_severity_not_in_list(self):
        self.assert_rejected("Severity is not valid", severity="bad")

    # Technique: branch coverage - priority check is true
    def test_priority_not_in_list(self):
        self.assert_rejected("Priority is not valid", priority="bad")

    # Technique: branch coverage - component check is true
    def test_component_not_in_list(self):
        self.assert_rejected("Component not found", component="bad")

    # Technique: branch coverage - version check is true
    def test_version_does_not_match(self):
        self.assert_rejected("Version must look like", version="bad")

    # Technique: branch coverage - 'attachments is None' is true, version is
    # empty
    def test_optional_values_left_out(self):
        bug = BugWorkflow.submit_bug(self.bugs, self.user, self.project,
                                     "Title", "Text", "low", "low", "Steps")
        self.assertEqual(bug.component, "General")
        self.assertEqual(bug.version, "")
        self.assertEqual(bug.attachments, [])

    # Technique: branch coverage - file type check is true
    def test_attachment_type_branch(self):
        files = [{"filename": "a.exe", "size": 10}]
        self.assert_rejected("type not allowed", attachments=files)

    # Technique: branch coverage - size <= 0 is true
    def test_attachment_empty_branch(self):
        files = [{"filename": "a.txt", "size": -1}]
        self.assert_rejected("Attachment is empty", attachments=files)

    # Technique: branch coverage - size > maximum is true
    def test_attachment_too_large_branch(self):
        files = [{"filename": "a.txt", "size": 9000000}]
        self.assert_rejected("larger than 5 MB", attachments=files)

    # Technique: branch coverage - attachment loop repeats
    def test_second_attachment_is_checked(self):
        files = [{"filename": "a.txt", "size": 10},
                 {"filename": "b.exe", "size": 10}]
        self.assert_rejected("type not allowed", attachments=files)

    # Technique: branch coverage - every check is false, no existing bugs
    def test_all_checks_false(self):
        bug = self.submit()
        self.assertEqual(bug.bug_id, "BUG-1")
        self.assertEqual(list(self.bugs), ["BUG-1"])

    # Technique: branch coverage - same project check is false
    def test_existing_bug_in_other_project(self):
        other = Project("Mobile app", "manager1")
        self.submit(project=other, component="General")
        self.assertEqual(self.submit().bug_id, "BUG-2")

    # Technique: branch coverage - same project true, same title false
    def test_existing_bug_with_other_title(self):
        self.submit(title="Another bug")
        self.assertEqual(self.submit().bug_id, "BUG-2")

    # Technique: branch coverage - same project true, same title true
    def test_existing_bug_with_same_title(self):
        self.submit()
        self.assert_rejected("already exists")

    # Technique: branch coverage - the while loop in next_bug_id runs
    def test_bug_id_already_used(self):
        # after deleting BUG-1 only BUG-2 is left, so BUG-2 is not free
        self.submit(title="First")
        second = self.submit(title="Second")
        del self.bugs["BUG-1"]
        third = self.submit(title="Third")
        self.assertEqual(third.bug_id, "BUG-3")
        self.assertIs(self.bugs["BUG-2"], second)


if __name__ == "__main__":
    unittest.main()
