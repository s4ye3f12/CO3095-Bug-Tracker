import unittest

from ji239042056.test.submit_bug_base import SubmitBugBase


class TestSubmitBugStatements(SubmitBugBase):
    """US11 - statement coverage tests for submit_bug."""

    # Technique: statement coverage - runs the "User not found" line
    def test_user_not_found(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: statement coverage - runs the "account has been deactivated"
    # line
    def test_user_deactivated(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: statement coverage - runs the "account is locked" line
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: statement coverage - runs the "Your role cannot" line
    def test_role_not_allowed(self):
        self.user.role = "team member"
        self.assert_rejected("Your role cannot")

    # Technique: statement coverage - runs the "Project not found" line
    def test_project_not_found(self):
        self.assert_rejected("Project not found", project=None)

    # Technique: statement coverage - runs the error line for each required
    # text and the title length
    def test_text_errors(self):
        self.assert_rejected("Title is required", title="")
        self.assert_rejected("100 characters or fewer", title="a" * 101)
        self.assert_rejected("Description is required", description="")
        self.assert_rejected("Reproduction steps", reproduction_steps="")

    # Technique: statement coverage - runs the error line for each value from a
    # fixed list and the version
    def test_value_errors(self):
        self.assert_rejected("Severity is not valid", severity="huge")
        self.assert_rejected("Priority is not valid", priority="soon")
        self.assert_rejected("Component not found", component="Search")
        self.assert_rejected("Version must look like", version="one")

    # Technique: statement coverage - runs each error line in check_attachments
    def test_attachment_errors(self):
        for filename, size, message in [("a.exe", 1, "type not allowed"),
                                        ("a.png", 0, "is empty"),
                                        ("a.png", 5242881, "larger than")]:
            with self.subTest(message=message):
                self.assert_rejected(message, attachments=[
                    {"filename": filename, "size": size}])

    # Technique: statement coverage - runs the line that changes attachments
    # from None to a list, and every line that creates the bug
    def test_bug_created(self):
        bug = self.submit(attachments=None)
        self.assertEqual(bug.attachments, [])
        self.assertEqual((bug.component, bug.version), ("Login", "1.2.3"))
        self.assertEqual(bug.history[0]["action"], "Bug submitted")
        self.assertIs(self.bugs["BUG-1"], bug)

    # Technique: statement coverage - runs the "title already exists" line
    def test_title_used(self):
        self.submit()
        self.assert_rejected("already exists")

    # Technique: statement coverage - runs the line in next_bug_id that adds 1
    # to the number
    def test_id_taken(self):
        self.bugs["BUG-2"] = self.submit(title="Other")
        del self.bugs["BUG-1"]
        self.assertEqual(self.submit().bug_id, "BUG-3")


if __name__ == "__main__":
    unittest.main()
