import unittest

from ji239042056.test.transition_status_base import TransitionStatusBase


# Test the shortest text we allow and how many steps a bug can
# move at once, which should only ever be one
class TestTransitionStatusBoundaries(TransitionStatusBase):
    """US12 - boundary value analysis tests for transition_status."""

    # Technique: boundary value analysis - resolution length 0, below the
    # minimum
    def test_resolution_empty(self):
        self.assert_rejected("Resolution is required",
                             self.make_bug("In Progress"), "Resolved", "")

    # Technique: boundary value analysis - one space, still length 0 when
    # stripped
    def test_resolution_one_space(self):
        self.assert_rejected("Resolution is required",
                             self.make_bug("In Progress"), "Resolved", " ")

    # Technique: boundary value analysis - resolution length 1, the minimum
    def test_resolution_one_character(self):
        bug = self.move(self.make_bug("In Progress"), "Resolved", "a")
        self.assertEqual(bug.history[0]["resolution"], "a")

    # Technique: boundary value analysis - assignee length 0, below the minimum
    def test_assignee_empty(self):
        bug = self.make_bug("Open")
        bug.assignee = ""
        self.assert_rejected("must be assigned", bug, "In Progress")

    # Technique: boundary value analysis - assignee length 1, the minimum
    def test_assignee_one_character(self):
        bug = self.make_bug("Open")
        bug.assignee = "a"
        self.assertEqual(self.move(bug, "In Progress").status, "In Progress")

    # Technique: boundary value analysis - 0 steps forward, below the 1 allowed
    def test_zero_steps(self):
        self.assert_rejected("already Open", self.make_bug("Open"), "Open")

    # Technique: boundary value analysis - 1 step forward, exactly what is
    # allowed
    def test_one_step(self):
        bug = self.move(self.make_bug("Open"), "In Progress")
        self.assertEqual(bug.status, "In Progress")

    # Technique: boundary value analysis - 2 steps forward, above the 1 allowed
    def test_two_steps(self):
        self.assert_rejected("cannot move from Open to Resolved",
                             self.make_bug("Open"), "Resolved")

    # Technique: boundary value analysis - low, mid-range and high resolution
    # lengths, there is no maximum so 1000 is used as a high value
    def test_resolution_low_mid_range_and_high(self):
        for length in [10, 500, 1000]:
            with self.subTest(length=length):
                text = "a" * length
                bug = self.move(self.make_bug("In Progress"), "Resolved",
                                text)
                self.assertEqual(bug.history[0]["resolution"], text)


if __name__ == "__main__":
    unittest.main()
