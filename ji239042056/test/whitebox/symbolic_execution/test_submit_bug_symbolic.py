# US11 - Submit a bug, submit_bug
# White-box technique: Symbolic Execution

import unittest

from source.models import Project
from ji239042056.test.submit_bug_base import SubmitBugBase

FILES = [{"filename": "a.png", "size": 1}]


# The path tree and the meaning of the short names, such as USER_OK, are in
# submit_bug_paths.txt
class TestSubmitBugSymbolic(SubmitBugBase):

    # Path 1: user is None
    def test_path_1(self):
        self.user = None
        self.assert_rejected("User not found")

    # Path 2: user is not None AND not user.active
    def test_path_2(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Path 3: user is not None AND user.active AND user.locked
    def test_path_3(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Path 4: user is not None AND user.active AND not user.locked AND
    # user.role not in SUBMIT_ROLES
    def test_path_4(self):
        self.user.role = "team member"
        self.assert_rejected("Your role cannot")

    # Path 5: USER_OK AND project is None
    def test_path_5(self):
        self.assert_rejected("Project not found", project=None)

    # Path 6: USER_OK AND project is not None AND is_blank(title)
    def test_path_6(self):
        self.assert_rejected("Title is required", title=" ")

    # Path 7: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) > MAX_TITLE_LENGTH
    def test_path_7(self):
        self.assert_rejected("100 characters", title="a" * 101)

    # Path 8: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND is_blank(description)
    def test_path_8(self):
        self.assert_rejected("Description is required", description="")

    # Path 9: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND
    # is_blank(reproduction_steps)
    def test_path_9(self):
        self.assert_rejected("Reproduction steps", reproduction_steps="")

    # Path 10: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity not in SEVERITIES
    def test_path_10(self):
        self.assert_rejected("Severity is not valid", severity="huge")

    # Path 11: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority not
    # in PRIORITIES
    def test_path_11(self):
        self.assert_rejected("Priority is not valid", priority="soon")

    # Path 12: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component not in project.components
    def test_path_12(self):
        self.assert_rejected("Component not found", component="Search")

    # Path 13: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version)))
    def test_path_13(self):
        self.assert_rejected("Version must look like", version="1.2.3.4")

    # Path 14: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is None AND
    # check_attachments(attachments) works AND for existing in bugs.values()
    # runs 0 times
    def test_path_14(self):
        bug = self.submit(attachments=None)
        self.assertEqual(self.bugs, {"BUG-1": bug})
        self.assertEqual(bug.attachments, [])

    # Path 15: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is None AND
    # check_attachments(attachments) works AND for existing in bugs.values()
    # runs once AND existing.project == project.name AND existing.title.lower()
    # == title.lower()
    def test_path_15(self):
        self.submit()
        self.assert_rejected("already exists", attachments=None)

    # Path 16: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is None AND
    # check_attachments(attachments) works AND for existing in bugs.values()
    # runs once AND existing.project == project.name AND existing.title.lower()
    # != title.lower()
    def test_path_16(self):
        self.submit(title="Other bug")
        bug = self.submit(attachments=None)
        self.assertEqual((bug.bug_id, bug.attachments), ("BUG-2", []))

    # Path 17: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is None AND
    # check_attachments(attachments) works AND for existing in bugs.values()
    # runs once AND existing.project != project.name
    def test_path_17(self):
        self.submit(project=Project("Shop", "manager1"), component="General")
        bug = self.submit(attachments=None)
        self.assertEqual((bug.bug_id, bug.attachments), ("BUG-2", []))

    # Path 18: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is not None
    # AND check_attachments(attachments) raises
    def test_path_18(self):
        self.assert_rejected("type not allowed", attachments=[
            {"filename": "a.exe", "size": 1}])

    # Path 19: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is not None
    # AND check_attachments(attachments) works AND for existing in
    # bugs.values() runs 0 times
    def test_path_19(self):
        bug = self.submit(attachments=FILES)
        self.assertEqual(self.bugs, {"BUG-1": bug})
        self.assertEqual(bug.attachments, FILES)

    # Path 20: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is not None
    # AND check_attachments(attachments) works AND for existing in
    # bugs.values() runs once AND existing.project == project.name AND
    # existing.title.lower() == title.lower()
    def test_path_20(self):
        self.submit()
        self.assert_rejected("already exists", attachments=FILES)

    # Path 21: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is not None
    # AND check_attachments(attachments) works AND for existing in
    # bugs.values() runs once AND existing.project == project.name AND
    # existing.title.lower() != title.lower()
    def test_path_21(self):
        self.submit(title="Other bug")
        bug = self.submit(attachments=FILES)
        self.assertEqual((bug.bug_id, bug.attachments), ("BUG-2", FILES))

    # Path 22: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is not None
    # AND check_attachments(attachments) works AND for existing in
    # bugs.values() runs once AND existing.project != project.name
    def test_path_22(self):
        self.submit(project=Project("Shop", "manager1"), component="General")
        bug = self.submit(attachments=FILES)
        self.assertEqual((bug.bug_id, bug.attachments), ("BUG-2", FILES))


if __name__ == "__main__":
    unittest.main()
