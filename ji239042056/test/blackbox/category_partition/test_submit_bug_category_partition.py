import unittest

from source.models import Bug, Project
from ji239042056.test.submit_bug_base import SubmitBugBase


# The frames are numbered in the same order as the choices in submit_bug.txt
class TestSubmitBugCategoryPartition(SubmitBugBase):
    """US11 - category partition tests for submit_bug."""

    def file(self, filename="a.png", size=1):
        return {"filename": filename, "size": size}

    def assert_submitted(self, version, attachments, expected):
        bug = self.submit(version=version, attachments=attachments)
        self.assertEqual(self.bugs, {"BUG-1": bug})
        self.assertEqual((bug.version, bug.attachments, bug.status),
                         (version, expected, "Open"))

    # Technique: category partition - frame 1 <error>, User account = not found
    def test_frame_1(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: category partition - frame 2 <error>, User account =
    # deactivated
    def test_frame_2(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: category partition - frame 3 <error>, User account = locked
    def test_frame_3(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: category partition - frame 4 <error>, User role = cannot
    # submit bugs
    def test_frame_4(self):
        self.user.role = "team member"
        self.assert_rejected("Your role cannot")

    # Technique: category partition - frame 5 <error>, Project = not found
    def test_frame_5(self):
        self.assert_rejected("Project not found", project=None)

    # Technique: category partition - frame 6 <error>, Title = blank
    def test_frame_6(self):
        self.assert_rejected("Title is required", title=" ")

    # Technique: category partition - frame 7 <error>, Title = over 100
    # characters
    def test_frame_7(self):
        self.assert_rejected("100 characters or fewer", title="a" * 101)

    # Technique: category partition - frame 8 <error>, Title = already used in
    # this project
    def test_frame_8(self):
        self.submit(title="Login fails")
        self.assert_rejected("already exists", title="LOGIN FAILS")

    # Technique: category partition - frame 9 <single>, Title = already used in
    # another project
    def test_frame_9(self):
        self.submit(title="Login fails")
        other = Project("Shop", "manager1")
        bug = self.submit(title="Login fails", project=other,
                          component="General")
        self.assertEqual((bug.bug_id, bug.project), ("BUG-2", "Shop"))

    # Technique: category partition - frame 10 <error>, Description = blank
    def test_frame_10(self):
        self.assert_rejected("Description is required", description="")

    # Technique: category partition - frame 11 <error>, Reproduction steps =
    # blank
    def test_frame_11(self):
        self.assert_rejected("Reproduction steps are required",
                             reproduction_steps=" ")

    # Technique: category partition - frame 12 <error>, Severity = not in the
    # list
    def test_frame_12(self):
        self.assert_rejected("Severity is not valid", severity="huge")

    # Technique: category partition - frame 13 <error>, Priority = not in the
    # list
    def test_frame_13(self):
        self.assert_rejected("Priority is not valid", priority="soon")

    # Technique: category partition - frame 14 <error>, Component = not in the
    # project
    def test_frame_14(self):
        self.assert_rejected("Component not found", component="Search")

    # Technique: category partition - frame 15 <error>, Version = wrong format
    def test_frame_15(self):
        self.assert_rejected("Version must look like", version="v1")

    # Technique: category partition - frame 16 <error>, Attachments = type not
    # allowed
    def test_frame_16(self):
        self.assert_rejected("Attachment type not allowed",
                             attachments=[self.file("virus.exe")])

    # Technique: category partition - frame 17 <error>, Attachments = empty
    # file
    def test_frame_17(self):
        self.assert_rejected("Attachment is empty",
                             attachments=[self.file(size=0)])

    # Technique: category partition - frame 18 <error>, Attachments = over 5 MB
    def test_frame_18(self):
        self.assert_rejected("larger than 5 MB",
                             attachments=[self.file(size=5242881)])

    # Technique: category partition - frame 19 <single>, Attachments = several
    def test_frame_19(self):
        files = [self.file("a.png"), self.file("b.log"), self.file("c.pdf")]
        self.assertEqual(self.submit(attachments=files).attachments, files)

    # Technique: category partition - frame 20 <single>, Next bug ID = already
    # taken
    def test_frame_20(self):
        self.bugs["BUG-2"] = Bug("BUG-2", "Other bug", "No effect",
                                 "Website", "tom", "high", "low")
        self.assertEqual(self.submit().bug_id, "BUG-3")

    # Technique: category partition - frame 21, User account = working, User
    # role = can submit bugs, Project = exists, Title = new, Description =
    # given, Reproduction steps = given, Severity = in the list, Priority = in
    # the list, Component = in the project, Version = empty, Attachments =
    # none, Next bug ID = free
    def test_frame_21(self):
        self.assert_submitted("", None, [])

    # Technique: category partition - frame 22, User account = working, User
    # role = can submit bugs, Project = exists, Title = new, Description =
    # given, Reproduction steps = given, Severity = in the list, Priority = in
    # the list, Component = in the project, Version = empty, Attachments = one,
    # Next bug ID = free
    def test_frame_22(self):
        self.assert_submitted("", [self.file()], [self.file()])

    # Technique: category partition - frame 23, User account = working, User
    # role = can submit bugs, Project = exists, Title = new, Description =
    # given, Reproduction steps = given, Severity = in the list, Priority = in
    # the list, Component = in the project, Version = two parts, Attachments =
    # none, Next bug ID = free
    def test_frame_23(self):
        self.assert_submitted("1.2", None, [])

    # Technique: category partition - frame 24, User account = working, User
    # role = can submit bugs, Project = exists, Title = new, Description =
    # given, Reproduction steps = given, Severity = in the list, Priority = in
    # the list, Component = in the project, Version = two parts, Attachments =
    # one, Next bug ID = free
    def test_frame_24(self):
        self.assert_submitted("1.2", [self.file()], [self.file()])

    # Technique: category partition - frame 25, User account = working, User
    # role = can submit bugs, Project = exists, Title = new, Description =
    # given, Reproduction steps = given, Severity = in the list, Priority = in
    # the list, Component = in the project, Version = three parts, Attachments
    # = none, Next bug ID = free
    def test_frame_25(self):
        self.assert_submitted("1.2.3", None, [])

    # Technique: category partition - frame 26, User account = working, User
    # role = can submit bugs, Project = exists, Title = new, Description =
    # given, Reproduction steps = given, Severity = in the list, Priority = in
    # the list, Component = in the project, Version = three parts, Attachments
    # = one, Next bug ID = free
    def test_frame_26(self):
        self.assert_submitted("1.2.3", [self.file()], [self.file()])


if __name__ == "__main__":
    unittest.main()
