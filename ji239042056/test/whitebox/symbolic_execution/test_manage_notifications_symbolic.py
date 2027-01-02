# US17 - Notifications, manage_notifications
# White-box technique: Symbolic Execution

import unittest

from ji239042056.test.notifications_base import NotificationsBase


# The path tree and the meaning of the short names, such as USER_OK, are in
# manage_notifications_paths.txt
class TestManageNotificationsSymbolic(NotificationsBase):

    # Path 1: bug is None
    def test_path_1(self):
        self.bug = None
        self.assert_rejected("Bug not found")

    # Path 2: bug is not None AND user is None
    def test_path_2(self):
        self.user = None
        self.assert_rejected("User not found")

    # Path 3: bug is not None AND user is not None AND not user.active
    def test_path_3(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Path 4: bug is not None AND user is not None AND user.active AND
    # user.locked
    def test_path_4(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Path 5: bug is not None AND USER_OK AND event not in NOTIFICATION_EVENTS
    def test_path_5(self):
        self.assert_rejected("Event is not valid", "deleted")

    # Path 6: bug is not None AND USER_OK AND event in NOTIFICATION_EVENTS AND
    # preferences is None AND for username in bug.watchers runs 0 times AND not
    # notifications
    def test_path_6(self):
        self.preferences = None
        self.bug.watchers = []
        self.assertEqual(self.notify(), [])
        self.assertEqual(self.bug.history, [])

    # Path 7: bug is not None AND USER_OK AND event in NOTIFICATION_EVENTS AND
    # preferences is None AND for username in bug.watchers runs once AND not
    # can_be_notified(bug, user, users.get(username)) AND not notifications
    def test_path_7(self):
        self.preferences = None
        self.bug.watchers = ["jen"]
        self.assertEqual(self.notify(), [])
        self.assertEqual(self.bug.history, [])

    # Path 8: bug is not None AND USER_OK AND event in NOTIFICATION_EVENTS AND
    # preferences is None AND for username in bug.watchers runs once AND
    # can_be_notified(bug, user, users.get(username)) AND
    # read_preferences(preferences) works AND wants_notification(bug, event,
    # settings) AND notifications
    def test_path_8(self):
        self.preferences = None
        self.assertEqual(self.recipients(), ["sam"])
        self.assertEqual(len(self.bug.history), 1)

    # Path 9: bug is not None AND USER_OK AND event in NOTIFICATION_EVENTS AND
    # preferences is not None AND for username in bug.watchers runs 0 times AND
    # not notifications
    def test_path_9(self):
        self.bug.watchers = []
        self.assertEqual(self.notify(), [])
        self.assertEqual(self.bug.history, [])

    # Path 10: bug is not None AND USER_OK AND event in NOTIFICATION_EVENTS AND
    # preferences is not None AND for username in bug.watchers runs once AND
    # not can_be_notified(bug, user, users.get(username)) AND not notifications
    def test_path_10(self):
        self.watcher.active = False
        self.assertEqual(self.notify(), [])
        self.assertEqual(self.bug.history, [])

    # Path 11: bug is not None AND USER_OK AND event in NOTIFICATION_EVENTS AND
    # preferences is not None AND for username in bug.watchers runs once AND
    # can_be_notified(bug, user, users.get(username)) AND
    # read_preferences(preferences) raises
    def test_path_11(self):
        self.preferences["sam"] = {"events": ["deleted"]}
        self.assert_rejected("Enabled events are not valid")

    # Path 12: bug is not None AND USER_OK AND event in NOTIFICATION_EVENTS AND
    # preferences is not None AND for username in bug.watchers runs once AND
    # can_be_notified(bug, user, users.get(username)) AND
    # read_preferences(preferences) works AND wants_notification(bug, event,
    # settings) AND notifications
    def test_path_12(self):
        self.preferences["sam"] = {"min_severity": "medium"}
        self.assertEqual(self.recipients(), ["sam"])
        self.assertEqual(len(self.bug.history), 1)

    # Path 13: bug is not None AND USER_OK AND event in NOTIFICATION_EVENTS AND
    # preferences is not None AND for username in bug.watchers runs once AND
    # can_be_notified(bug, user, users.get(username)) AND
    # read_preferences(preferences) works AND not wants_notification(bug,
    # event, settings) AND not notifications
    def test_path_13(self):
        self.preferences["sam"] = {"mute_all": True}
        self.assertEqual(self.notify(), [])
        self.assertEqual(self.bug.history, [])


if __name__ == "__main__":
    unittest.main()
