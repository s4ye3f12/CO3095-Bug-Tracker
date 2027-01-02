# US11 - Submit a bug, submit_bug
# White-box technique: Concolic Testing

import unittest

from source.models import Project
from ji239042056.test.submit_bug_base import SubmitBugBase

FILES = [{"filename": "a.png", "size": 1}]


# The short names, such as USER_OK, are explained in
# symbolic_execution/submit_bug_paths.txt
class TestSubmitBugConcolic(SubmitBugBase):

    # Run 1: starting input, a valid bug with one attachment when another bug
    # is saved, path constraint: USER_OK AND project is not None AND not
    # is_blank(title) AND len(title) <= MAX_TITLE_LENGTH AND not
    # is_blank(description) AND not is_blank(reproduction_steps) AND severity
    # in SEVERITIES AND priority in PRIORITIES AND component in
    # project.components AND not (version != "" and (not
    # re.fullmatch(VERSION_PATTERN, version))) AND attachments is not None AND
    # check_attachments(attachments) works AND for existing in bugs.values()
    # runs once AND existing.project == project.name AND existing.title.lower()
    # != title.lower()
    def test_run_1(self):
        self.submit(title="Logout is slow")
        bug = self.submit(attachments=FILES)
        self.assertEqual((bug.bug_id, bug.attachments), ("BUG-2", FILES))

    # Run 2: flips "existing.title.lower() != title.lower()" from run 1, new
    # path constraint: USER_OK AND project is not None AND not is_blank(title)
    # AND len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is not None
    # AND check_attachments(attachments) works AND for existing in
    # bugs.values() runs once AND existing.project == project.name AND
    # existing.title.lower() == title.lower()
    def test_run_2(self):
        self.submit()
        self.assert_rejected("already exists", attachments=FILES)

    # Run 3: flips "existing.project == project.name" from run 1, new path
    # constraint: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is not None
    # AND check_attachments(attachments) works AND for existing in
    # bugs.values() runs once AND existing.project != project.name
    def test_run_3(self):
        self.submit(project=Project("Mobile app", "manager1"),
                    component="General")
        bug = self.submit(attachments=FILES)
        self.assertEqual((bug.bug_id, bug.attachments), ("BUG-2", FILES))

    # Run 4: flips "for existing in bugs.values() runs once" from run 1, new
    # path constraint: USER_OK AND project is not None AND not is_blank(title)
    # AND len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is not None
    # AND check_attachments(attachments) works AND for existing in
    # bugs.values() runs 0 times
    def test_run_4(self):
        bug = self.submit(attachments=FILES)
        self.assertEqual(self.bugs, {"BUG-1": bug})
        self.assertEqual(bug.attachments, FILES)

    # Run 5: flips "check_attachments(attachments) works" from run 1, new path
    # constraint: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is not None
    # AND check_attachments(attachments) raises
    def test_run_5(self):
        self.assert_rejected("is empty", attachments=[
            {"filename": "a.png", "size": 0}])

    # Run 6: flips "attachments is not None" from run 1, new path constraint:
    # USER_OK AND project is not None AND not is_blank(title) AND len(title) <=
    # MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component in project.components AND not (version != "" and
    # (not re.fullmatch(VERSION_PATTERN, version))) AND attachments is None AND
    # check_attachments(attachments) works AND for existing in bugs.values()
    # runs 0 times
    def test_run_6(self):
        bug = self.submit(attachments=None)
        self.assertEqual(self.bugs, {"BUG-1": bug})
        self.assertEqual(bug.attachments, [])

    # Run 7: flips "not (version != "" and (not re.fullmatch(VERSION_PATTERN,
    # version)))" from run 1, new path constraint: USER_OK AND project is not
    # None AND not is_blank(title) AND len(title) <= MAX_TITLE_LENGTH AND not
    # is_blank(description) AND not is_blank(reproduction_steps) AND severity
    # in SEVERITIES AND priority in PRIORITIES AND component in
    # project.components AND (version != "" and (not
    # re.fullmatch(VERSION_PATTERN, version)))
    def test_run_7(self):
        self.assert_rejected("Version must look like", version="v2")

    # Run 8: flips "component in project.components" from run 1, new path
    # constraint: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority in
    # PRIORITIES AND component not in project.components
    def test_run_8(self):
        self.assert_rejected("Component not found", component="Payments")

    # Run 9: flips "priority in PRIORITIES" from run 1, new path constraint:
    # USER_OK AND project is not None AND not is_blank(title) AND len(title) <=
    # MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity in SEVERITIES AND priority not
    # in PRIORITIES
    def test_run_9(self):
        self.assert_rejected("Priority is not valid", priority="critical")

    # Run 10: flips "severity in SEVERITIES" from run 1, new path constraint:
    # USER_OK AND project is not None AND not is_blank(title) AND len(title) <=
    # MAX_TITLE_LENGTH AND not is_blank(description) AND not
    # is_blank(reproduction_steps) AND severity not in SEVERITIES
    def test_run_10(self):
        self.assert_rejected("Severity is not valid", severity="urgent")

    # Run 11: flips "not is_blank(reproduction_steps)" from run 1, new path
    # constraint: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND not is_blank(description) AND
    # is_blank(reproduction_steps)
    def test_run_11(self):
        self.assert_rejected("Reproduction steps", reproduction_steps=None)

    # Run 12: flips "not is_blank(description)" from run 1, new path
    # constraint: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) <= MAX_TITLE_LENGTH AND is_blank(description)
    def test_run_12(self):
        self.assert_rejected("Description is required", description="  ")

    # Run 13: flips "len(title) <= MAX_TITLE_LENGTH" from run 1, new path
    # constraint: USER_OK AND project is not None AND not is_blank(title) AND
    # len(title) > MAX_TITLE_LENGTH
    def test_run_13(self):
        self.assert_rejected("100 characters", title="b" * 150)

    # Run 14: flips "not is_blank(title)" from run 1, new path constraint:
    # USER_OK AND project is not None AND is_blank(title)
    def test_run_14(self):
        self.assert_rejected("Title is required", title=None)

    # Run 15: flips "project is not None" from run 1, new path constraint:
    # USER_OK AND project is None
    def test_run_15(self):
        self.assert_rejected("Project not found", project=None)

    # Run 16: flips "user.role in SUBMIT_ROLES" from run 1, new path
    # constraint: user is not None AND user.active AND not user.locked AND
    # user.role not in SUBMIT_ROLES
    def test_run_16(self):
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")

    # Run 17: flips "not user.locked" from run 1, new path constraint: user is
    # not None AND user.active AND user.locked
    def test_run_17(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Run 18: flips "user.active" from run 1, new path constraint: user is not
    # None AND not user.active
    def test_run_18(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Run 19: flips "user is not None" from run 1, new path constraint: user is
    # None
    def test_run_19(self):
        self.user = None
        self.assert_rejected("User not found")


if __name__ == "__main__":
    unittest.main()
