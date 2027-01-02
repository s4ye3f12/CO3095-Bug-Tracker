import unittest

from source.bug_workflow import BugWorkflow
from source.models import Project
from ji239042056.test.submit_bug_base import SubmitBugBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestSubmitBugMutation(SubmitBugBase):
    """US11 - mutation testing tests for submit_bug."""

    # Technique: mutation testing - COR, a 'not' is added to or removed from
    # each user check, and ROR, 'is None' changed to 'is not None'
    def test_user_checks(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found")
        self.user = user
        user.active = False
        self.assert_rejected("deactivated")
        user.active = True
        user.locked = True
        self.assert_rejected("locked")
        user.locked = False
        self.assertEqual(self.submit().status, "Open")

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the role
    # check
    def test_role_check(self):
        self.user.role = "team member"
        self.assert_rejected("Your role cannot")

    # Technique: mutation testing - ROR, 'len(title) > 100' changed to '>=',
    # '<' or '==', and UOI, 100 changed to 99 or 101
    def test_title_limit(self):
        self.assertEqual(len(self.submit(title="a" * 100).title), 100)
        self.assert_rejected("100 characters", title="b" * 101)
        self.assert_rejected("100 characters", title="b" * 102)

    # Technique: mutation testing - ROR, 'size <= 0' changed to '<' or '==',
    # and ABS, the size changed to abs(size)
    def test_attachment_minimum(self):
        for size in [0, -1]:
            with self.subTest(size=size):
                self.assert_rejected("is empty", attachments=[
                    {"filename": "a.png", "size": size}])
        files = [{"filename": "a.png", "size": 1}]
        self.assertEqual(self.submit(attachments=files).attachments, files)

    # Technique: mutation testing - ROR, 'size > MAX_ATTACHMENT_SIZE' changed
    # to '>=', and AOR, a '*' in 5 * 1024 * 1024 changed to another operator
    def test_attachment_maximum(self):
        files = [{"filename": "a.png", "size": 5242880}]
        self.assertEqual(self.submit(attachments=files).attachments, files)
        files = [{"filename": "a.png", "size": 5242881}]
        self.assert_rejected("larger than", title="Other", attachments=files)

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the file
    # type check
    def test_attachment_type(self):
        self.assert_rejected("type not allowed", attachments=[
            {"filename": "a.exe", "size": 1}])

    # Technique: mutation testing - AOR, 'len(bugs) + 1' or 'number + 1'
    # changed to '-' or '*', and ROR, 'in bugs' changed to 'not in bugs'
    def test_bug_id(self):
        self.assertEqual(BugWorkflow.next_bug_id({}), "BUG-1")
        bugs = {"BUG-3": None, "BUG-4": None}
        self.assertEqual(BugWorkflow.next_bug_id(bugs), "BUG-5")

    # Technique: mutation testing - COR, 'or' changed to 'and' in is_blank, and
    # ROR, '==' changed to '!='
    def test_blank_text(self):
        self.assert_rejected("Title is required", title=None)
        self.assert_rejected("Title is required", title=" ")
        self.assert_rejected("Description is required", description=" ")
        self.assert_rejected("Reproduction steps", reproduction_steps=" ")

    # Technique: mutation testing - COR, 'and' changed to 'or' in the version
    # check, a 'not' removed, and ROR, '!=' changed to '=='
    def test_version(self):
        self.assertEqual(self.submit(title="One", version="").version, "")
        self.assertEqual(self.submit(title="Two", version="1.2").version,
                         "1.2")
        self.assert_rejected("Version must look like", version="bad")

    # Technique: mutation testing - ROR, '==' changed to '!=' in the project
    # and title comparisons
    def test_duplicate_title(self):
        self.submit(title="Same")
        self.submit(title="Other")
        self.assert_rejected("already exists", title="SAME")
        shop = Project("Shop", "manager1")
        self.assertEqual(self.submit(title="Same", project=shop,
                                     component="General").bug_id, "BUG-3")

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for each
    # fixed list, and 'is None' changed to 'is not None' for the project and
    # attachments
    def test_other_values(self):
        self.assert_rejected("Severity is not valid", severity="bad")
        self.assert_rejected("Priority is not valid", priority="bad")
        self.assert_rejected("Component not found", component="bad")
        self.assert_rejected("Project not found", project=None)
        self.assertEqual(self.submit(attachments=None).attachments, [])


if __name__ == "__main__":
    unittest.main()
