import unittest

from ji239042056.test.notifications_base import NotificationsBase


class TestManageNotificationsStatements(NotificationsBase):
    """US17 - statement coverage tests for manage_notifications."""

    # Technique: statement coverage - runs the "Bug not found" line
    def test_bug_not_found(self):
        self.bug = None
        self.assert_rejected("Bug not found")

    # Technique: statement coverage - runs the "User not found" line
    def test_user_not_found(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: statement coverage - runs the "account has been deactivated"
    # line
    def test_user_deactivated(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: statement coverage - runs the "account is locked" line
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: statement coverage - runs the "Event is not valid" line
    def test_event_not_valid(self):
        self.assert_rejected("Event is not valid", "deleted")

    # Technique: statement coverage - runs both error lines in read_preferences
    def test_preference_errors(self):
        self.preferences["sam"] = {"min_severity": "huge"}
        self.assert_rejected("Minimum severity is not valid")
        self.preferences["sam"] = {"events": ["deleted"]}
        self.assert_rejected("Enabled events are not valid")

    # Technique: statement coverage - runs the line that changes preferences
    # from None, and the lines that save the notification and the history
    def test_notification_created(self):
        self.preferences = None
        self.assertEqual(self.recipients(), ["sam"])
        self.assertEqual(self.bug.history[0]["action"],
                         "Notifications created for comment_added: 1")

    # Technique: statement coverage - runs both 'return False' lines in
    # can_be_notified and 'continue' in the watchers loop
    def test_watchers_skipped(self):
        self.bug.watchers = ["jen", "sam"]
        self.watcher.active = False
        self.assertEqual(self.notify(), [])

    # Technique: statement coverage - runs each 'return False' line in
    # wants_notification
    def test_not_wanted(self):
        for settings in [{"mute_all": True}, {"muted_bugs": ["BUG-1"]},
                         {"events": []}]:
            with self.subTest(settings=settings):
                self.preferences["sam"] = settings
                self.assertEqual(self.notify(), [])

    # Technique: statement coverage - runs 'return True' in wants_notification
    def test_serious_bug(self):
        self.bug.severity = "critical"
        self.preferences["sam"] = {"events": []}
        self.assertEqual(self.recipients("assigned"), ["sam"])


if __name__ == "__main__":
    unittest.main()
