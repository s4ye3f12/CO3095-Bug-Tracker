import unittest

from ji239042056.test.notifications_base import NotificationsBase
from source.models import User

SEVERITIES = ["low", "medium", "high", "critical"]


class TestNotificationsBoundaries(NotificationsBase):
    """US17 - boundary value analysis tests for manage_notifications."""

    def check_severity(self, severity, minimum, expected,
                       event="comment_added"):
        with self.subTest(severity=severity, minimum=minimum, event=event):
            self.bug.severity = severity
            self.preferences = {"sam": {"min_severity": minimum}}
            self.assertEqual(self.recipients(event), expected)

    # Technique: boundary value analysis - one below each minimum severity
    def test_just_below_the_minimum(self):
        self.check_severity("low", "medium", [])
        self.check_severity("medium", "high", [])
        self.check_severity("high", "critical", [])

    # Technique: boundary value analysis - exactly on each minimum severity
    def test_on_the_minimum(self):
        for severity in SEVERITIES:
            self.check_severity(severity, severity, ["sam"])

    # Technique: boundary value analysis - one above each minimum severity
    def test_just_above_the_minimum(self):
        self.check_severity("medium", "low", ["sam"])
        self.check_severity("high", "medium", ["sam"])
        self.check_severity("critical", "high", ["sam"])

    # Technique: boundary value analysis - the two ends of the severity scale
    def test_ends_of_the_scale(self):
        self.check_severity("low", "critical", [])
        self.check_severity("critical", "low", ["sam"])

    # Technique: boundary value analysis - medium is the highest severity that
    # follows the minimum for important events, high is the first to ignore it
    def test_important_events_start_at_high(self):
        for event in ["assigned", "deadline_overdue"]:
            self.check_severity("medium", "critical", [], event)
            self.check_severity("high", "critical", ["sam"], event)

    # Technique: boundary value analysis - 0, 1 and 2 watchers
    def test_number_of_watchers(self):
        self.users["amy"] = User("amy", "hash", "tester")
        for watchers in [[], ["sam"], ["sam", "amy"]]:
            with self.subTest(count=len(watchers)):
                self.bug.watchers = watchers
                self.bug.history = []
                self.assertEqual(self.recipients(), watchers)
                self.assertEqual(len(self.bug.history),
                                 1 if watchers else 0)

    # Technique: boundary value analysis - no events enabled is the smallest
    # list, so only important events for serious bugs get through
    def test_no_events_enabled(self):
        self.bug.severity = "high"
        self.preferences = {"sam": {"events": []}}
        self.assertEqual(self.recipients("comment_added"), [])
        self.assertEqual(self.recipients("assigned"), ["sam"])

    # Technique: boundary value analysis - low, mid-range and high numbers of
    # watchers, there is no maximum so 20 is used as a high value
    def test_watchers_low_mid_range_and_high(self):
        for count in [3, 10, 20]:
            with self.subTest(count=count):
                watchers = ["user" + str(number) for number in range(count)]
                for username in watchers:
                    self.users[username] = User(username, "hash", "tester")
                self.bug.watchers = watchers
                self.assertEqual(self.recipients(), watchers)


if __name__ == "__main__":
    unittest.main()
