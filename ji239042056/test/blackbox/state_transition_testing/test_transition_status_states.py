import unittest

from ji239042056.test.transition_status_base import TransitionStatusBase

STATUSES = ["Open", "In Progress", "Resolved", "Closed", "Reopened"]

# every move the story allows, all other moves must be rejected
VALID_MOVES = [
    ("Open", "In Progress"),
    ("In Progress", "Resolved"),
    ("Resolved", "Closed"),
    ("Resolved", "Reopened"),
    ("Closed", "Reopened"),
    ("Reopened", "In Progress"),
]


class TestTransitionStatusStates(TransitionStatusBase):
    """US12 - state transition tests for transition_status."""

    # Technique: state transition testing - all 6 valid transitions
    def test_valid_transitions(self):
        for start, end in VALID_MOVES:
            with self.subTest(start=start, end=end):
                bug = self.move(self.make_bug(start), end)
                self.assertEqual(bug.status, end)
                self.assertEqual(len(bug.history), 1)

    # Technique: state transition testing - all 19 invalid transitions
    def test_invalid_transitions(self):
        # this tries every pair of statuses and skips the valid ones, so all
        # the moves that are left should be rejected
        for start in STATUSES:
            for end in STATUSES:
                if (start, end) in VALID_MOVES:
                    continue
                with self.subTest(start=start, end=end):
                    if start == end:
                        message = "already " + start
                    else:
                        message = "cannot move from " + start + " to " + end
                    self.assert_rejected(message, self.make_bug(start), end)

    # Technique: state transition testing - a path through every status
    def test_full_life_of_a_bug(self):
        bug = self.make_bug("Open")
        self.move(bug, "In Progress")
        self.assertIsNone(bug.resolved_at)
        self.move(bug, "Resolved")
        resolved_at = bug.resolved_at
        self.assertIsNotNone(resolved_at)
        self.move(bug, "Closed")
        self.assertEqual(bug.resolved_at, resolved_at)
        self.move(bug, "Reopened")
        self.assertIsNone(bug.resolved_at)
        self.move(bug, "In Progress")
        self.assertEqual(len(bug.history), 5)


if __name__ == "__main__":
    unittest.main()
