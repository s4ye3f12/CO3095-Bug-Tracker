# US17 - Notifications, manage_notifications
# White-box technique: Concolic Testing

import unittest

from ji239042056.test.notifications_base import NotificationsBase


# The short names, such as USER_OK, are explained in
# symbolic_execution/manage_notifications_paths.txt
class TestManageNotificationsConcolic(NotificationsBase):

    # Run 1: starting input, sam watches the bug and wants comment_added
    # events, path constraint: bug is not None AND USER_OK AND event in
    # NOTIFICATION_EVENTS AND preferences is not None AND for username in
    # bug.watchers runs once AND can_be_notified(bug, user,
    # users.get(username)) AND read_preferences(preferences) works AND
    # wants_notification(bug, event, settings) AND notifications
    def test_run_1(self):
        self.preferences["sam"] = {"events": ["comment_added"]}
        self.assertEqual(self.recipients(), ["sam"])
        self.assertEqual(len(self.bug.history), 1)

    # Run 2: flips "wants_notification(bug, event, settings)" from run 1, new
    # path constraint: bug is not None AND USER_OK AND event in
    # NOTIFICATION_EVENTS AND preferences is not None AND for username in
    # bug.watchers runs once AND can_be_notified(bug, user,
    # users.get(username)) AND read_preferences(preferences) works AND not
    # wants_notification(bug, event, settings) AND not notifications
    def test_run_2(self):
        self.preferences["sam"] = {"muted_bugs": ["BUG-1"]}
        self.assertEqual(self.notify(), [])
        self.assertEqual(self.bug.history, [])

    # Run 3: flips "read_preferences(preferences) works" from run 1, new path
    # constraint: bug is not None AND USER_OK AND event in NOTIFICATION_EVENTS
    # AND preferences is not None AND for username in bug.watchers runs once
    # AND can_be_notified(bug, user, users.get(username)) AND
    # read_preferences(preferences) raises
    def test_run_3(self):
        self.preferences["sam"] = {"min_severity": "huge"}
        self.assert_rejected("Minimum severity is not valid")

    # Run 4: flips "can_be_notified(bug, user, users.get(username))" from run
    # 1, new path constraint: bug is not None AND USER_OK AND event in
    # NOTIFICATION_EVENTS AND preferences is not None AND for username in
    # bug.watchers runs once AND not can_be_notified(bug, user,
    # users.get(username)) AND not notifications
    def test_run_4(self):
        self.watcher.locked = True
        self.assertEqual(self.notify(), [])
        self.assertEqual(self.bug.history, [])

    # Run 5: flips "for username in bug.watchers runs once" from run 1, new
    # path constraint: bug is not None AND USER_OK AND event in
    # NOTIFICATION_EVENTS AND preferences is not None AND for username in
    # bug.watchers runs 0 times AND not notifications
    def test_run_5(self):
        self.bug.watchers = []
        self.assertEqual(self.notify(), [])
        self.assertEqual(self.bug.history, [])

    # Run 6: flips "preferences is not None" from run 1, new path constraint:
    # bug is not None AND USER_OK AND event in NOTIFICATION_EVENTS AND
    # preferences is None AND for username in bug.watchers runs 0 times AND not
    # notifications
    def test_run_6(self):
        self.preferences = None
        self.bug.watchers = []
        self.assertEqual(self.notify(), [])
        self.assertEqual(self.bug.history, [])

    # Run 7: flips "event in NOTIFICATION_EVENTS" from run 1, new path
    # constraint: bug is not None AND USER_OK AND event not in
    # NOTIFICATION_EVENTS
    def test_run_7(self):
        self.assert_rejected("Event is not valid", "closed")

    # Run 8: flips "not user.locked" from run 1, new path constraint: bug is
    # not None AND user is not None AND user.active AND user.locked
    def test_run_8(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Run 9: flips "user.active" from run 1, new path constraint: bug is not
    # None AND user is not None AND not user.active
    def test_run_9(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Run 10: flips "user is not None" from run 1, new path constraint: bug is
    # not None AND user is None
    def test_run_10(self):
        self.user = None
        self.assert_rejected("User not found")

    # Run 11: flips "bug is not None" from run 1, new path constraint: bug is
    # None
    def test_run_11(self):
        self.bug = None
        self.assert_rejected("Bug not found")


if __name__ == "__main__":
    unittest.main()
