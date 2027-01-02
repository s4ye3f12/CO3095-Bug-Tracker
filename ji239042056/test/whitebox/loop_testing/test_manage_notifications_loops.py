import unittest

from source.bug_workflow import NOTIFICATION_EVENTS
from source.models import User
from ji239042056.test.notifications_base import NotificationsBase


# n is 7 for the events because there are 7 events. There is no maximum number
# of watchers, so n = 5 is used.
class TestManageNotificationsLoops(NotificationsBase):
    """US17 - loop testing tests for manage_notifications."""

    def check_watchers(self, count):
        names = ["user" + str(number) for number in range(count)]
        for name in names:
            self.users[name] = User(name, "hash", "tester")
        self.bug.watchers = names
        self.assertEqual(self.recipients(), names)
        self.assertEqual(len(self.bug.history), 1 if count else 0)

    def check_events(self, count):
        # there are 7 events, so the eighth one is a repeat
        events = (NOTIFICATION_EVENTS + ["created"])[:count]
        self.preferences["sam"] = {"events": events}
        for event in NOTIFICATION_EVENTS:
            self.assertEqual(self.recipients(event),
                             ["sam"] if event in events else [])
        if count:
            self.preferences["sam"] = {"events": events[:-1] + ["deleted"]}
            self.assert_rejected("Enabled events are not valid")

    # Technique: loop testing - watchers loop, skipped
    def test_watchers_skip(self):
        self.check_watchers(0)

    # Technique: loop testing - watchers loop, 1 iteration
    def test_watchers_one(self):
        self.check_watchers(1)

    # Technique: loop testing - watchers loop, 2 iterations
    def test_watchers_two(self):
        self.check_watchers(2)

    # Technique: loop testing - watchers loop, n - 1 = 4 iterations
    def test_watchers_n_minus_1(self):
        self.check_watchers(4)

    # Technique: loop testing - watchers loop, n = 5 iterations
    def test_watchers_n(self):
        self.check_watchers(5)

    # Technique: loop testing - watchers loop, n + 1 = 6 iterations
    def test_watchers_n_plus_1(self):
        self.check_watchers(6)

    # Technique: loop testing - events loop in read_preferences, skipped
    def test_events_skip(self):
        self.check_events(0)

    # Technique: loop testing - events loop in read_preferences, 1 iteration
    def test_events_one(self):
        self.check_events(1)

    # Technique: loop testing - events loop in read_preferences, 2 iterations
    def test_events_two(self):
        self.check_events(2)

    # Technique: loop testing - events loop in read_preferences, n - 1 = 6
    # iterations
    def test_events_n_minus_1(self):
        self.check_events(6)

    # Technique: loop testing - events loop in read_preferences, n = 7
    # iterations
    def test_events_n(self):
        self.check_events(7)

    # Technique: loop testing - events loop in read_preferences, n + 1 = 8
    # iterations
    def test_events_n_plus_1(self):
        self.check_events(8)


if __name__ == "__main__":
    unittest.main()
