import unittest

from ji239042056.test.deadline_base import CREATED, DeadlineBase


class TestDeadlineBoundaries(DeadlineBase):
    """US14 - boundary value analysis tests for the deadline functions."""

    # A medium bug gets 7 days, so half of the time is 4 January at 21:00

    # Technique: boundary value analysis - around the warning threshold
    def test_warning_threshold(self):
        cases = [("2026-01-04T20:59:59", "On track"),
                 ("2026-01-04T21:00:00", "On track"),
                 ("2026-01-04T21:00:01", "Due soon")]
        for now, expected in cases:
            with self.subTest(now=now):
                self.assertEqual(self.status_at(now), expected)

    # Technique: boundary value analysis - around the deadline
    def test_deadline_passing(self):
        cases = [("2026-01-08T08:59:59", "Due soon"),
                 ("2026-01-08T09:00:00", "Due soon"),
                 ("2026-01-08T09:00:01", "Overdue")]
        for now, expected in cases:
            with self.subTest(now=now):
                self.assertEqual(self.status_at(now), expected)

    # Technique: boundary value analysis - around the time of creation
    def test_time_of_creation(self):
        self.assert_error("before the bug was created", self.status_at,
                          "2026-01-01T08:59:59")
        self.assertEqual(self.status_at(CREATED), "On track")

    # Technique: boundary value analysis - warning ratio at 0 and 1
    def test_warning_ratio_limits(self):
        cases = [(0, CREATED, "On track"),
                 (0, "2026-01-01T09:00:01", "Due soon"),
                 (1, "2026-01-08T09:00:00", "On track"),
                 (1, "2026-01-08T09:00:01", "Overdue")]
        for ratio, now, expected in cases:
            with self.subTest(ratio=ratio, now=now):
                self.assertEqual(self.status_at(now, ratio), expected)

    # Technique: boundary value analysis - warning ratio just outside 0 to 1
    def test_warning_ratio_outside_limits(self):
        for ratio in [-0.01, 1.01]:
            with self.subTest(ratio=ratio):
                self.assert_error("Warning ratio", self.status_at, CREATED,
                                  ratio)

    # Technique: boundary value analysis - deadline one second in the past
    def test_deadline_just_before_now(self):
        self.assert_rejected("in the past", "2026-01-02T08:59:59")

    # Technique: boundary value analysis - deadline now and one second later
    def test_deadline_from_now(self):
        for deadline in ["2026-01-02T09:00:00", "2026-01-02T09:00:01"]:
            with self.subTest(deadline=deadline):
                self.set_deadline(deadline)
                self.assertEqual(self.bug.deadline, deadline)

    # Technique: boundary value analysis - yesterday and today without a time
    def test_date_only_limits(self):
        self.assert_rejected("in the past", "2026-01-01")
        self.set_deadline("2026-01-02")
        self.assertEqual(self.bug.deadline, "2026-01-02T23:59:59")

    # Technique: boundary value analysis - the last second of each default
    def test_default_days(self):
        cases = [("urgent", "2026-01-02"), ("high", "2026-01-04"),
                 ("medium", "2026-01-08"), ("low", "2026-01-15")]
        for priority, day in cases:
            with self.subTest(priority=priority):
                self.bug = self.make_bug(priority)
                self.assertEqual(self.status_at(day + "T09:00:00"),
                                 "Due soon")
                self.assertEqual(self.status_at(day + "T09:00:01"),
                                 "Overdue")

    # Technique: boundary value analysis - low, mid-range and high warning
    # ratios inside the limits 0 to 1, checked when 3.5 of 7 days are used
    def test_warning_ratio_low_mid_range_and_high(self):
        cases = [(0.1, "Due soon"), (0.5, "On track"), (0.9, "On track")]
        for ratio, expected in cases:
            with self.subTest(ratio=ratio):
                self.assertEqual(self.status_at("2026-01-04T21:00:00", ratio),
                                 expected)

    # Technique: boundary value analysis - low, mid-range and high times
    # between the creation and the deadline
    def test_time_low_mid_range_and_high(self):
        cases = [("2026-01-02T09:00:00", "On track"),
                 ("2026-01-05T09:00:00", "Due soon"),
                 ("2026-01-07T09:00:00", "Due soon")]
        for now, expected in cases:
            with self.subTest(now=now):
                self.assertEqual(self.status_at(now), expected)


if __name__ == "__main__":
    unittest.main()
