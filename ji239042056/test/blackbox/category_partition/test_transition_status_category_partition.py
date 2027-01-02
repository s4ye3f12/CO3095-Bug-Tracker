import unittest

from ji239042056.test.transition_status_base import TransitionStatusBase


# The frames are numbered in the same order as the choices in
# transition_status.txt
class TestTransitionStatusCategoryPartition(TransitionStatusBase):
    """US12 - category partition tests for transition_status."""

    def assert_moved(self, old_status, new_status):
        bug = self.make_bug(old_status)
        self.assertIs(self.move(bug, new_status), bug)
        self.assertEqual(bug.status, new_status)
        self.assertEqual(bug.history[0]["action"], "Status changed from "
                         + old_status + " to " + new_status)
        return bug

    # Technique: category partition - frame 1 <error>, Bug = not found
    def test_frame_1(self):
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.move(None, "In Progress")

    # Technique: category partition - frame 2 <error>, User account = not found
    def test_frame_2(self):
        self.user = None
        self.assert_rejected("User not found", self.make_bug(), "In Progress")

    # Technique: category partition - frame 3 <error>, User account =
    # deactivated
    def test_frame_3(self):
        self.user.active = False
        self.assert_rejected("deactivated", self.make_bug(), "In Progress")

    # Technique: category partition - frame 4 <error>, User account = locked
    def test_frame_4(self):
        self.user.locked = True
        self.assert_rejected("locked", self.make_bug(), "In Progress")

    # Technique: category partition - frame 5 <error>, New status = not in the
    # list
    def test_frame_5(self):
        self.assert_rejected("Status is not valid", self.make_bug(), "Done")

    # Technique: category partition - frame 6 <error>, New status = same as the
    # current status
    def test_frame_6(self):
        self.assert_rejected("already Open", self.make_bug(), "Open")

    # Technique: category partition - frame 7 <error>, New status = skips a
    # step
    def test_frame_7(self):
        self.assert_rejected("cannot move from Open to Closed",
                             self.make_bug(), "Closed")

    # Technique: category partition - frame 8 <error>, User role = not allowed
    # to make this move
    def test_frame_8(self):
        self.user.role = "tester"
        self.assert_rejected("Your role cannot", self.make_bug(),
                             "In Progress")

    # Technique: category partition - frame 9 <error>, Assignee = nobody
    def test_frame_9(self):
        bug = self.make_bug()
        bug.assignee = None
        self.assert_rejected("must be assigned", bug, "In Progress")

    # Technique: category partition - frame 10 <error>, Resolution = blank
    def test_frame_10(self):
        self.assert_rejected("Resolution is required",
                             self.make_bug("In Progress"), "Resolved", " ")

    # Technique: category partition - frame 11, Bug = exists, User account =
    # working, Current status = Open, New status = In Progress, User role =
    # allowed to make this move, Assignee = given
    def test_frame_11(self):
        bug = self.assert_moved("Open", "In Progress")
        self.assertNotIn("resolution", bug.history[0])

    # Technique: category partition - frame 12, Bug = exists, User account =
    # working, Current status = In Progress, New status = Resolved, User role =
    # allowed to make this move, Resolution = given
    def test_frame_12(self):
        bug = self.assert_moved("In Progress", "Resolved")
        self.assertEqual(bug.resolved_at, bug.history[0]["time"])
        self.assertEqual(bug.history[0]["resolution"],
                         "Fixed the click handler")

    # Technique: category partition - frame 13, Bug = exists, User account =
    # working, Current status = Resolved, New status = Closed, User role =
    # allowed to make this move
    def test_frame_13(self):
        bug = self.assert_moved("Resolved", "Closed")
        self.assertEqual(bug.resolved_at, "2026-01-01T10:00:00")

    # Technique: category partition - frame 14, Bug = exists, User account =
    # working, Current status = Resolved, New status = Reopened, User role =
    # allowed to make this move
    def test_frame_14(self):
        bug = self.assert_moved("Resolved", "Reopened")
        self.assertIsNone(bug.resolved_at)

    # Technique: category partition - frame 15, Bug = exists, User account =
    # working, Current status = Closed, New status = Reopened, User role =
    # allowed to make this move
    def test_frame_15(self):
        bug = self.assert_moved("Closed", "Reopened")
        self.assertIsNone(bug.resolved_at)

    # Technique: category partition - frame 16, Bug = exists, User account =
    # working, Current status = Reopened, New status = In Progress, User role =
    # allowed to make this move, Assignee = given
    def test_frame_16(self):
        bug = self.assert_moved("Reopened", "In Progress")
        self.assertNotIn("resolution", bug.history[0])


if __name__ == "__main__":
    unittest.main()
