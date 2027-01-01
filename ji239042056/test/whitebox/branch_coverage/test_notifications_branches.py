import unittest

from source.bug_workflow import DEFAULT_PREFERENCES, BugWorkflow
from ji239042056.test.notifications_base import NotificationsBase


class TestNotificationsBranches(NotificationsBase):
    """US17 - branch coverage tests for manage_notifications and its
    helpers."""

    def can_be_notified(self):
        return BugWorkflow.can_be_notified(self.bug, self.user, self.watcher)

    def wants(self, event="comment_added", **changes):
        settings = dict(DEFAULT_PREFERENCES)
        settings.update(changes)
        return BugWorkflow.wants_notification(self.bug, event, settings)

    # Technique: branch coverage - 'bug is None' is true
    def test_bug_is_none(self):
        self.bug = None
        self.assert_rejected("Bug not found")

    # Technique: branch coverage - 'user is None' is true
    def test_user_is_none(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: branch coverage - 'not user.active' is true
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: branch coverage - 'user.locked' is true
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: branch coverage - NOTIFICATION_EVENTS check is true
    def test_event_not_valid(self):
        self.assert_rejected("Event is not valid", "bad")

    # Technique: branch coverage - 'preferences is None' is true, then false
    def test_preferences_is_none(self):
        self.preferences = None
        self.assertEqual(self.recipients(), ["sam"])
        self.preferences = {"sam": {"mute_all": True}}
        self.assertEqual(self.recipients(), [])

    # Technique: branch coverage - the watcher loop runs 0 times and
    # 'if notifications' is false
    def test_no_watchers(self):
        self.bug.watchers = []
        self.assertEqual(self.notify(), [])
        self.assertEqual(self.bug.history, [])

    # Technique: branch coverage - 'continue' is used for the first watcher,
    # then the second is added and 'if notifications' is true
    def test_loop_continues(self):
        self.bug.watchers = ["jen", "sam"]
        self.assertEqual(self.recipients(), ["sam"])
        self.assertEqual(len(self.bug.history), 1)

    # Technique: branch coverage - each part of the first check in
    # can_be_notified is true
    def test_watcher_missing_or_same_user(self):
        self.watcher = None
        self.assertFalse(self.can_be_notified())
        self.watcher = self.user
        self.assertFalse(self.can_be_notified())

    # Technique: branch coverage - each part of the second check in
    # can_be_notified is true, then both are false
    def test_watcher_account(self):
        self.watcher.active = False
        self.assertFalse(self.can_be_notified())
        self.watcher.active = True
        self.watcher.locked = True
        self.assertFalse(self.can_be_notified())
        self.watcher.locked = False
        self.assertTrue(self.can_be_notified())

    # Technique: branch coverage - both returns in can_see_bug
    def test_private_bug(self):
        self.assertTrue(self.can_be_notified())
        self.bug.private = True
        self.assertFalse(self.can_be_notified())
        self.bug.reporter = "sam"
        self.assertTrue(self.can_be_notified())

    # Technique: branch coverage - both checks in read_preferences are false,
    # and the events loop runs 0 times
    def test_read_preferences(self):
        self.assertEqual(BugWorkflow.read_preferences({}, "sam"),
                         DEFAULT_PREFERENCES)
        settings = BugWorkflow.read_preferences({"sam": {"events": []}},
                                                "sam")
        self.assertEqual(settings["events"], [])
        self.assertEqual(settings["min_severity"], "low")

    # Technique: branch coverage - each check in read_preferences is true
    def test_preferences_not_valid(self):
        self.preferences = {"sam": {"min_severity": "bad"}}
        self.assert_rejected("Minimum severity")
        self.preferences = {"sam": {"events": ["bad"]}}
        self.assert_rejected("Enabled events")

    # Technique: branch coverage - 'mute_all' is true
    def test_mute_all(self):
        self.bug.severity = "critical"
        self.assertFalse(self.wants("assigned", mute_all=True))

    # Technique: branch coverage - both parts of the important event check are
    # true, then each part is false on its own
    def test_important_event_parts(self):
        self.bug.severity = "high"
        self.assertTrue(self.wants("assigned", events=[]))
        self.assertFalse(self.wants("resolved", events=[]))
        self.bug.severity = "medium"
        self.assertFalse(self.wants("assigned", events=[]))

    # Technique: branch coverage - muted bug check is true
    def test_bug_is_muted(self):
        self.assertFalse(self.wants(muted_bugs=["BUG-1"]))

    # Technique: branch coverage - enabled event check is true
    def test_event_not_enabled(self):
        self.assertFalse(self.wants(events=["created"]))

    # Technique: branch coverage - every check in wants_notification is false,
    # so the severity comparison gives both results
    def test_severity_comparison(self):
        self.assertTrue(self.wants(min_severity="medium"))
        self.assertFalse(self.wants(min_severity="high"))


if __name__ == "__main__":
    unittest.main()
