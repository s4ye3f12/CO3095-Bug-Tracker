import unittest

from ji239042056.test.assign_bug_base import AssignBugBase


# The frames are numbered in the same order as the choices in assign_bug.txt
class TestAssignBugCategoryPartition(AssignBugBase):
    """US13 - category partition tests for assign_bug."""

    # Technique: category partition - frame 1 <error>, Bug = not found
    def test_frame_1(self):
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.assign()

    # Technique: category partition - frame 2 <error>, User account = not found
    def test_frame_2(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: category partition - frame 3 <error>, User account =
    # deactivated
    def test_frame_3(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: category partition - frame 4 <error>, User account = locked
    def test_frame_4(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: category partition - frame 5 <error>, User role = cannot
    # assign bugs
    def test_frame_5(self):
        self.user.role = "developer"
        self.assert_rejected("Your role cannot")

    # Technique: category partition - frame 6 <error>, Bug status = Resolved or
    # Closed
    def test_frame_6(self):
        self.bug.status = "Closed"
        self.assert_rejected("when it is Closed")

    # Technique: category partition - frame 7 <error>, Developers = no users at
    # all
    def test_frame_7(self):
        self.users = {}
        self.assert_rejected("There are no users")

    # Technique: category partition - frame 8 <error>, Developers = none are
    # working
    def test_frame_8(self):
        self.users["amy"].active = False
        self.users["ben"].locked = True
        self.assert_rejected("No developer is available")

    # Technique: category partition - frame 9 <single>, Developers = one
    def test_frame_9(self):
        del self.users["amy"]
        self.assert_assigned("ben")

    # Technique: category partition - frame 10 <error>, Workloads = every
    # developer is full
    def test_frame_10(self):
        self.give_work("amy", 5)
        self.give_work("ben", 5)
        self.assert_rejected("maximum workload")

    # Technique: category partition - frame 11, Bug = exists, User account =
    # working, User role = can assign bugs, Bug status = unfinished, Bug
    # priority = low or medium, Bug component = handled by nobody, Developers =
    # two, Workloads = different
    def test_frame_11(self):
        self.give_work("amy", 2)
        self.give_work("ben", 1)
        self.assert_assigned("ben")

    # Technique: category partition - frame 12, Bug = exists, User account =
    # working, User role = can assign bugs, Bug status = unfinished, Bug
    # priority = low or medium, Bug component = handled by nobody, Developers =
    # two, Workloads = same, different high priority counts
    def test_frame_12(self):
        self.give_work("amy", 1, "high")
        self.give_work("ben", 1, "low")
        self.assert_assigned("ben")

    # Technique: category partition - frame 13, Bug = exists, User account =
    # working, User role = can assign bugs, Bug status = unfinished, Bug
    # priority = low or medium, Bug component = handled by nobody, Developers =
    # two, Workloads = same in every way
    def test_frame_13(self):
        self.give_work("amy", 1)
        self.give_work("ben", 1)
        self.assert_assigned("amy")

    # Technique: category partition - frame 14, Bug = exists, User account =
    # working, User role = can assign bugs, Bug status = unfinished, Bug
    # priority = low or medium, Bug component = handled by one developer,
    # Developers = two
    def test_frame_14(self):
        self.give_work("ben", 2)
        self.assert_assigned("ben", {"ben": ["General"]})

    # Technique: category partition - frame 15, Bug = exists, User account =
    # working, User role = can assign bugs, Bug status = unfinished, Bug
    # priority = high or urgent, Bug component = handled by nobody, Developers
    # = two, Workloads = every developer is at the maximum
    def test_frame_15(self):
        self.bug.priority = "urgent"
        self.give_work("amy", 6)
        self.give_work("ben", 5)
        self.assert_assigned("ben")

    # Technique: category partition - frame 16, Bug = exists, User account =
    # working, User role = can assign bugs, Bug status = unfinished, Bug
    # priority = high or urgent, Bug component = handled by nobody, Developers
    # = two, Workloads = different
    def test_frame_16(self):
        self.bug.priority = "urgent"
        self.give_work("amy", 2)
        self.give_work("ben", 1)
        self.assert_assigned("ben")

    # Technique: category partition - frame 17, Bug = exists, User account =
    # working, User role = can assign bugs, Bug status = unfinished, Bug
    # priority = high or urgent, Bug component = handled by nobody, Developers
    # = two, Workloads = same, different high priority counts
    def test_frame_17(self):
        self.bug.priority = "urgent"
        self.give_work("amy", 1, "high")
        self.give_work("ben", 1, "low")
        self.assert_assigned("ben")

    # Technique: category partition - frame 18, Bug = exists, User account =
    # working, User role = can assign bugs, Bug status = unfinished, Bug
    # priority = high or urgent, Bug component = handled by nobody, Developers
    # = two, Workloads = same in every way
    def test_frame_18(self):
        self.bug.priority = "urgent"
        self.give_work("amy", 1)
        self.give_work("ben", 1)
        self.assert_assigned("amy")

    # Technique: category partition - frame 19, Bug = exists, User account =
    # working, User role = can assign bugs, Bug status = unfinished, Bug
    # priority = high or urgent, Bug component = handled by one developer,
    # Developers = two
    def test_frame_19(self):
        self.bug.priority = "urgent"
        self.give_work("ben", 2)
        self.assert_assigned("ben", {"ben": ["General"]})


if __name__ == "__main__":
    unittest.main()
