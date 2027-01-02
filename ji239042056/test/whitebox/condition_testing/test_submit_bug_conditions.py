import unittest

from source.bug_workflow import BugWorkflow
from source.models import Project
from ji239042056.test.submit_bug_base import SubmitBugBase


class TestSubmitBugConditions(SubmitBugBase):
    """US11 - condition testing tests for submit_bug."""

    # Technique: condition testing - 'user is None' is true, then false
    def test_user_is_none(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found")
        self.user = user
        self.assertIn(self.submit(), self.bugs.values())

    # Technique: condition testing - 'not user.active' is true, then false
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")
        self.user.active = True
        self.assertIn(self.submit(), self.bugs.values())

    # Technique: condition testing - 'user.locked' is true, then false
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")
        self.user.locked = False
        self.assertIn(self.submit(), self.bugs.values())

    # Technique: condition testing - 'user.role not in SUBMIT_ROLES' is true,
    # then false
    def test_role_not_allowed(self):
        role = self.user.role
        self.user.role = "team member"
        self.assert_rejected("Your role cannot")
        self.user.role = role
        self.assertIn(self.submit(), self.bugs.values())

    # Technique: condition testing - 'project is None' is true, then false
    def test_project_is_none(self):
        self.assert_rejected("Project not found", project=None)
        self.assertEqual(self.submit().project, "Website")

    # Technique: condition testing - is_blank: 'text is None' is true, then
    # 'text.strip() == ""' is true, then both are false
    def test_is_blank(self):
        self.assertTrue(BugWorkflow.is_blank(None))
        self.assertTrue(BugWorkflow.is_blank("  "))
        self.assertFalse(BugWorkflow.is_blank(" a "))

    # Technique: condition testing - each is_blank check in submit_bug is true,
    # then false
    def test_required_text(self):
        for name in ["title", "description", "reproduction_steps"]:
            with self.subTest(name=name):
                self.assert_rejected("required", **{name: " "})
        bug = self.submit(title="a", description="b", reproduction_steps="c")
        self.assertEqual((bug.title, bug.description, bug.reproduction_steps),
                         ("a", "b", "c"))

    # Technique: condition testing - 'len(title) > MAX_TITLE_LENGTH' is true,
    # then false
    def test_title_length(self):
        self.assert_rejected("100 characters", title="a" * 101)
        self.assertEqual(self.submit(title="a" * 100).title, "a" * 100)

    # Technique: condition testing - the severity, priority and component
    # checks are true, then false
    def test_values_in_lists(self):
        for name in ["severity", "priority", "component"]:
            with self.subTest(name=name):
                self.assert_rejected(name.capitalize(), **{name: "bad"})
        bug = self.submit(severity="low", priority="high", component="General")
        self.assertEqual((bug.severity, bug.priority, bug.component),
                         ("low", "high", "General"))

    # Technique: condition testing - 'version != ""' is false, then true with
    # the pattern check both true and false
    def test_version(self):
        self.assertEqual(self.submit(title="One", version="").version, "")
        self.assertEqual(self.submit(title="Two", version="1.2").version,
                         "1.2")
        self.assert_rejected("Version must look like", version="1")

    # Technique: condition testing - 'attachments is None' is true, then false
    def test_attachments_is_none(self):
        files = [{"filename": "a.png", "size": 1}]
        self.assertEqual(self.submit(title="One",
                                     attachments=None).attachments, [])
        self.assertEqual(self.submit(title="Two",
                                     attachments=files).attachments, files)

    # Technique: condition testing - each condition in check_attachments is
    # true, then all are false
    def test_check_attachments(self):
        for filename, size, message in [("a.exe", 1, "type not allowed"),
                                        ("a.png", 0, "is empty"),
                                        ("a.png", 5242881, "larger than")]:
            with self.subTest(message=message):
                self.assert_rejected(message, attachments=[
                    {"filename": filename, "size": size}])
        files = [{"filename": "a.PNG", "size": 5242880}]
        self.assertEqual(self.submit(attachments=files).attachments, files)

    # Technique: condition testing - the project comparison is false, then true
    # with the title comparison both false and true
    def test_duplicate_title(self):
        self.submit(project=Project("Shop", "manager1"), component="General")
        self.submit()
        self.submit(title="Other")
        self.assertEqual(len(self.bugs), 3)
        self.assert_rejected("already exists")

    # Technique: condition testing - next_bug_id: the 'while' condition is
    # false, then true
    def test_next_bug_id(self):
        self.assertEqual(BugWorkflow.next_bug_id({}), "BUG-1")
        self.assertEqual(BugWorkflow.next_bug_id({"BUG-2": None}), "BUG-3")


if __name__ == "__main__":
    unittest.main()
