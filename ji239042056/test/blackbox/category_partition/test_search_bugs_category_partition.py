import unittest

from ji239042056.test.search_bugs_base import SearchBugsBase


# The frames are numbered in the same order as the choices in search_bugs.txt
class TestSearchBugsCategoryPartition(SearchBugsBase):
    """US15 - category partition tests for search_bugs."""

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

    # Technique: category partition - frame 4 <error>, User role = not a real
    # role
    def test_frame_4(self):
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")

    # Technique: category partition - frame 5 <error>, Status filter = not in
    # the list
    def test_frame_5(self):
        self.assert_rejected("Status is not valid", status="Done")

    # Technique: category partition - frame 6 <error>, Status filter = empty
    # list
    def test_frame_6(self):
        self.assert_rejected("Status list is empty", status=[])

    # Technique: category partition - frame 7 <single>, Status filter = several
    # statuses
    def test_frame_7(self):
        first = self.add_bug(status="Open")
        second = self.add_bug(status="Closed")
        self.add_bug(status="Resolved")
        self.assert_found([first, second], status=["Open", "Closed"])

    # Technique: category partition - frame 8 <error>, Severity filter = not in
    # the list
    def test_frame_8(self):
        self.assert_rejected("Severity is not valid", severity="huge")

    # Technique: category partition - frame 9 <single>, Severity filter = one
    # severity
    def test_frame_9(self):
        bug = self.add_bug(severity="low")
        self.add_bug(severity="high")
        self.assert_found([bug], severity="low")

    # Technique: category partition - frame 10 <error>, Assignee filter = blank
    def test_frame_10(self):
        self.assert_rejected("Assignee cannot be blank", assignee=" ")

    # Technique: category partition - frame 11 <single>, Assignee filter =
    # unassigned
    def test_frame_11(self):
        bug = self.add_bug()
        self.add_bug(assignee="amy")
        self.assert_found([bug], assignee="unassigned")

    # Technique: category partition - frame 12 <error>, Date range = not a date
    def test_frame_12(self):
        self.assert_rejected("From date is not a valid date",
                             date_from="today")

    # Technique: category partition - frame 13 <error>, Date range = from date
    # is after the to date
    def test_frame_13(self):
        self.assert_rejected("From date cannot be after",
                             date_from="2026-01-02", date_to="2026-01-01")

    # Technique: category partition - frame 14 <single>, Date range = only a
    # from date
    def test_frame_14(self):
        self.add_bug(created_at="2026-01-09T12:00:00")
        bug = self.add_bug()
        self.assert_found([bug], date_from="2026-01-10")

    # Technique: category partition - frame 15 <single>, Date range = only a to
    # date
    def test_frame_15(self):
        bug = self.add_bug()
        self.add_bug(created_at="2026-01-11T12:00:00")
        self.assert_found([bug], date_to="2026-01-10")

    # Technique: category partition - frame 16 <single>, Date range = both
    # dates
    def test_frame_16(self):
        self.add_bug(created_at="2026-01-09T12:00:00")
        bug = self.add_bug()
        self.add_bug(created_at="2026-01-11T12:00:00")
        self.assert_found([bug], date_from="2026-01-10", date_to="2026-01-10")

    # Technique: category partition - frame 17 <error>, Keyword = blank
    def test_frame_17(self):
        self.assert_rejected("Keyword cannot be blank", keyword=" ")

    # Technique: category partition - frame 18 <error>, Keyword = not text
    def test_frame_18(self):
        self.assert_rejected("Keyword must be text", keyword=5)

    # Technique: category partition - frame 19 <single>, Keyword = in the
    # description
    def test_frame_19(self):
        bug = self.add_bug(description="Timeout")
        self.add_bug()
        self.assert_found([bug], keyword="timeout")

    # Technique: category partition - frame 20 <single>, Keyword = in a comment
    def test_frame_20(self):
        bug = self.add_bug()
        self.add_bug()
        self.add_comment(bug, "Same timeout here")
        self.assert_found([bug], keyword="timeout")

    # Technique: category partition - frame 21 <single>, Bugs = none
    def test_frame_21(self):
        self.assert_found([])

    # Technique: category partition - frame 22 <single>, Bugs = private and
    # hidden from the user
    def test_frame_22(self):
        self.add_bug(private=True)
        self.assert_found([])

    # Technique: category partition - frame 23 <single>, Bugs = private but
    # reported by the user
    def test_frame_23(self):
        bug = self.add_bug(private=True, reporter="jen")
        self.assert_found([bug])

    # Technique: category partition - frame 24 <single>, Bugs = several with
    # different dates
    def test_frame_24(self):
        old = self.add_bug(created_at="2026-01-09T12:00:00")
        new = self.add_bug(created_at="2026-01-11T12:00:00")
        self.assert_found([new, old])

    # Technique: category partition - frame 25, User account = working, User
    # role = real role, Status filter = none, Severity filter = none, Assignee
    # filter = none, Date range = none, Keyword = none, Bugs = visible to the
    # user
    def test_frame_25(self):
        bug = self.add_bug(assignee="amy", title="Crash")
        self.assert_found([bug])

    # Technique: category partition - frame 26, User account = working, User
    # role = real role, Status filter = none, Severity filter = none, Assignee
    # filter = none, Date range = none, Keyword = in the title, Bugs = visible
    # to the user
    def test_frame_26(self):
        bug = self.add_bug(assignee="amy", title="Crash")
        # each of these only fails one of the filters
        self.add_bug(assignee="amy")
        self.assert_found([bug], keyword="crash")

    # Technique: category partition - frame 27, User account = working, User
    # role = real role, Status filter = none, Severity filter = none, Assignee
    # filter = a username, Date range = none, Keyword = none, Bugs = visible to
    # the user
    def test_frame_27(self):
        bug = self.add_bug(assignee="amy", title="Crash")
        # each of these only fails one of the filters
        self.add_bug(assignee="ben", title="Crash")
        self.assert_found([bug], assignee="AMY")

    # Technique: category partition - frame 28, User account = working, User
    # role = real role, Status filter = none, Severity filter = none, Assignee
    # filter = a username, Date range = none, Keyword = in the title, Bugs =
    # visible to the user
    def test_frame_28(self):
        bug = self.add_bug(assignee="amy", title="Crash")
        # each of these only fails one of the filters
        self.add_bug(assignee="ben", title="Crash")
        self.add_bug(assignee="amy")
        self.assert_found([bug], assignee="AMY", keyword="crash")

    # Technique: category partition - frame 29, User account = working, User
    # role = real role, Status filter = one status, Severity filter = none,
    # Assignee filter = none, Date range = none, Keyword = none, Bugs = visible
    # to the user
    def test_frame_29(self):
        bug = self.add_bug(assignee="amy", title="Crash")
        # each of these only fails one of the filters
        self.add_bug(status="Closed", assignee="amy", title="Crash")
        self.assert_found([bug], status="Open")

    # Technique: category partition - frame 30, User account = working, User
    # role = real role, Status filter = one status, Severity filter = none,
    # Assignee filter = none, Date range = none, Keyword = in the title, Bugs =
    # visible to the user
    def test_frame_30(self):
        bug = self.add_bug(assignee="amy", title="Crash")
        # each of these only fails one of the filters
        self.add_bug(status="Closed", assignee="amy", title="Crash")
        self.add_bug(assignee="amy")
        self.assert_found([bug], status="Open", keyword="crash")

    # Technique: category partition - frame 31, User account = working, User
    # role = real role, Status filter = one status, Severity filter = none,
    # Assignee filter = a username, Date range = none, Keyword = none, Bugs =
    # visible to the user
    def test_frame_31(self):
        bug = self.add_bug(assignee="amy", title="Crash")
        # each of these only fails one of the filters
        self.add_bug(status="Closed", assignee="amy", title="Crash")
        self.add_bug(assignee="ben", title="Crash")
        self.assert_found([bug], status="Open", assignee="AMY")

    # Technique: category partition - frame 32, User account = working, User
    # role = real role, Status filter = one status, Severity filter = none,
    # Assignee filter = a username, Date range = none, Keyword = in the title,
    # Bugs = visible to the user
    def test_frame_32(self):
        bug = self.add_bug(assignee="amy", title="Crash")
        # each of these only fails one of the filters
        self.add_bug(status="Closed", assignee="amy", title="Crash")
        self.add_bug(assignee="ben", title="Crash")
        self.add_bug(assignee="amy")
        self.assert_found([bug], status="Open", assignee="AMY",
                          keyword="crash")


if __name__ == "__main__":
    unittest.main()
