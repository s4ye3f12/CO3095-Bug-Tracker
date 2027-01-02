import unittest

from ji239042056.test.summary_report_base import SummaryReportBase


class TestSummaryReportBoundaries(SummaryReportBase):
    """US20 - boundary value analysis tests for the summary report."""

    def check_created(self, cases, **period):
        for created_at, expected in cases:
            with self.subTest(created_at=created_at):
                self.bugs = []
                self.add_bug(created_at=created_at)
                self.assertEqual(self.total(**period), expected)

    # Technique: boundary value analysis - around the start of the from date
    def test_from_date(self):
        self.check_created([("2026-01-09T23:59:59", 0),
                            ("2026-01-10T00:00:00", 1),
                            ("2026-01-10T00:00:01", 1)],
                           date_from="2026-01-10")

    # Technique: boundary value analysis - around the end of the to date
    def test_to_date(self):
        self.check_created([("2026-01-10T23:59:58", 1),
                            ("2026-01-10T23:59:59", 1),
                            ("2026-01-11T00:00:00", 0)],
                           date_to="2026-01-10")

    # Technique: boundary value analysis - around both dates when they include
    # a time
    def test_dates_with_times(self):
        self.check_created([("2026-01-10T08:59:59", 0),
                            ("2026-01-10T09:00:00", 1),
                            ("2026-01-10T17:00:00", 1),
                            ("2026-01-10T17:00:01", 0)],
                           date_from="2026-01-10T09:00:00",
                           date_to="2026-01-10T17:00:00")

    # Technique: boundary value analysis - from date one day before, on and one
    # day after the to date
    def test_date_order(self):
        self.add_bug()
        self.assertEqual(self.total(date_from="2026-01-09",
                                    date_to="2026-01-10"), 1)
        self.assertEqual(self.total(date_from="2026-01-10",
                                    date_to="2026-01-10"), 1)
        self.assert_rejected("From date cannot be after",
                             date_from="2026-01-11", date_to="2026-01-10")

    # Technique: boundary value analysis - a missing date has no limit, so the
    # earliest and latest dates are included
    def test_no_limits(self):
        self.add_bug(created_at="0001-01-01T00:00:00")
        self.add_bug(created_at="9999-12-31T23:59:59")
        self.assertEqual(self.total(), 2)
        self.assertEqual(self.total(date_from="2026-01-10"), 1)
        self.assertEqual(self.total(date_to="2026-01-10"), 1)

    # Technique: boundary value analysis - resolved one second before, at the
    # same time as, and after the bug was created
    def test_resolution_time(self):
        cases = [("2026-01-10T11:59:59", None, 1),
                 ("2026-01-10T12:00:00", 0.0, 0),
                 ("2026-01-10T12:00:36", 0.01, 0),
                 ("2026-01-10T13:00:00", 1.0, 0),
                 ("2026-01-11T12:00:00", 24.0, 0)]
        for resolved_at, hours, skipped in cases:
            with self.subTest(resolved_at=resolved_at):
                self.bugs = []
                self.add_resolved(resolved_at)
                report = self.report()
                self.assertEqual(report["totals"]["average_hours"], hours)
                self.assertEqual(report["skipped"], skipped)

    # Technique: boundary value analysis - average of 0, 1 and 2 resolved bugs
    def test_number_of_resolved_bugs(self):
        averages = []
        self.add_bug()
        for resolved_at in [None, "2026-01-10T13:00:00",
                            "2026-01-10T14:00:00"]:
            if resolved_at is not None:
                self.add_resolved(resolved_at)
            averages.append(self.report()["totals"]["average_hours"])
        self.assertEqual(averages, [None, 1.0, 1.5])

    # Technique: boundary value analysis - a bug resolved after the period is
    # still included, only the created date is checked
    def test_resolved_after_the_period(self):
        self.add_resolved("2026-01-12T12:00:00")
        self.assertEqual(
            self.report(date_to="2026-01-10")["totals"]["average_hours"],
            48.0)

    # Technique: boundary value analysis - low, mid-range and high dates
    # inside a range of one month
    def test_dates_low_mid_range_and_high(self):
        self.check_created([("2026-01-05T12:00:00", 1),
                            ("2026-01-16T12:00:00", 1),
                            ("2026-01-27T12:00:00", 1)],
                           date_from="2026-01-01", date_to="2026-01-31")


if __name__ == "__main__":
    unittest.main()
