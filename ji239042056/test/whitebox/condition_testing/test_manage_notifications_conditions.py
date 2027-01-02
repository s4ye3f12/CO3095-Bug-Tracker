import unittest

from ji239042056.test.notifications_base import NotificationsBase


class TestManageNotificationsConditions(NotificationsBase):
    """US17 - condition testing tests for manage_notifications."""

    # Technique: condition testing - 'bug is None' is true, then false
    def test_bug_is_none(self):
        bug = self.bug
        self.bug = None
        self.assert_rejected("Bug not found")
        self.bug = bug
        self.assertEqual(self.recipients(), ["sam"])

    # Technique: condition testing - 'user is None' is true, then false
    def test_user_is_none(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found")
        self.user = user
        self.assertEqual(self.recipients(), ["sam"])

    # Technique: condition testing - 'not user.active' is true, then false
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")
        self.user.active = True
        self.assertEqual(self.recipients(), ["sam"])

    # Technique: condition testing - 'user.locked' is true, then false
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")
        self.user.locked = False
        self.assertEqual(self.recipients(), ["sam"])

    # Technique: condition testing - 'event not in NOTIFICATION_EVENTS' is
    # true, then false
    def test_event_not_valid(self):
        self.assert_rejected("Event is not valid", "deleted")
        self.assertEqual(self.recipients("created"), ["sam"])

    # Technique: condition testing - 'preferences is None' is true, then false
    def test_preferences_is_none(self):
        self.preferences = None
        self.assertEqual(self.recipients(), ["sam"])
        self.preferences = {"sam": {"mute_all": True}}
        self.assertEqual(self.recipients(), [])

    # Technique: condition testing - read_preferences: both checks are true,
    # then false
    def test_read_preferences(self):
        self.preferences["sam"] = {"min_severity": "huge"}
        self.assert_rejected("Minimum severity is not valid")
        self.preferences["sam"] = {"events": ["deleted"]}
        self.assert_rejected("Enabled events are not valid")
        self.preferences["sam"] = {"min_severity": "medium",
                                   "events": ["comment_added"]}
        self.assertEqual(self.recipients(), ["sam"])

    # Technique: condition testing - can_be_notified: each condition stops the
    # notification in turn, then none do
    def test_can_be_notified(self):
        self.bug.watchers = ["nobody"]
        self.assertEqual(self.recipients(), [])
        self.bug.watchers = ["jen"]
        self.assertEqual(self.recipients(), [])
        self.bug.watchers = ["sam"]
        self.watcher.active = False
        self.assertEqual(self.recipients(), [])
        self.watcher.active = True
        self.watcher.locked = True
        self.assertEqual(self.recipients(), [])
        self.watcher.locked = False
        self.assertEqual(self.recipients(), ["sam"])

    # Technique: condition testing - the severity check is true with the event
    # check both true and false, then the severity check is false
    def test_important_events(self):
        self.preferences["sam"] = {"events": []}
        self.bug.severity = "high"
        self.assertEqual(self.recipients("assigned"), ["sam"])
        self.assertEqual(self.recipients("created"), [])
        self.bug.severity = "medium"
        self.assertEqual(self.recipients("assigned"), [])

    # Technique: condition testing - wants_notification: the mute, muted bug,
    # event and severity checks each stop it in turn, then none do
    def test_wants_notification(self):
        for settings in [{"mute_all": True}, {"muted_bugs": ["BUG-1"]},
                         {"events": ["created"]}, {"min_severity": "high"}]:
            with self.subTest(settings=settings):
                self.preferences["sam"] = settings
                self.assertEqual(self.recipients(), [])
        self.preferences["sam"] = {"min_severity": "medium"}
        self.assertEqual(self.recipients(), ["sam"])

    # Technique: condition testing - 'if notifications' is false, then true
    def test_history(self):
        self.watcher.active = False
        self.notify()
        self.assertEqual(self.bug.history, [])
        self.watcher.active = True
        self.notify()
        self.assertEqual(len(self.bug.history), 1)


if __name__ == "__main__":
    unittest.main()
