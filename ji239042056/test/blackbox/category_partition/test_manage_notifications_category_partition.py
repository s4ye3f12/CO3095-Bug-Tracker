import unittest

from source.models import User
from ji239042056.test.notifications_base import NotificationsBase


# The frames are numbered in the same order as the choices in
# manage_notifications.txt
class TestManageNotificationsCategoryPartition(NotificationsBase):
    """US17 - category partition tests for manage_notifications."""

    # Technique: category partition - frame 1 <error>, Bug = not found
    def test_frame_1(self):
        self.bug = None
        self.assert_rejected("Bug not found")

    # Technique: category partition - frame 2 <error>, User account = not found
    def test_frame_2(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: category partition - frame 3 <error>, User account =
    # deactivated
    def test_frame_3(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: category partition - frame 4 <error>, User account = locked
    def test_frame_4(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: category partition - frame 5 <error>, Event = not in the list
    def test_frame_5(self):
        self.assert_rejected("Event is not valid", "deleted")

    # Technique: category partition - frame 6 <error>, Preferences = minimum
    # severity is not valid
    def test_frame_6(self):
        self.preferences["sam"] = {"min_severity": "huge"}
        self.assert_rejected("Minimum severity is not valid")

    # Technique: category partition - frame 7 <error>, Preferences = events are
    # not valid
    def test_frame_7(self):
        self.preferences["sam"] = {"events": ["deleted"]}
        self.assert_rejected("Enabled events are not valid")

    # Technique: category partition - frame 8 <single>, Preferences =
    # everything is muted
    def test_frame_8(self):
        self.bug.severity = "critical"
        self.preferences["sam"] = {"mute_all": True}
        self.assertEqual(self.notify("assigned"), [])

    # Technique: category partition - frame 9 <single>, Watchers = none
    def test_frame_9(self):
        self.bug.watchers = []
        self.assertEqual(self.notify(), [])

    # Technique: category partition - frame 10 <single>, Watchers = only the
    # user
    def test_frame_10(self):
        self.bug.watchers = ["jen"]
        self.assertEqual(self.notify(), [])

    # Technique: category partition - frame 11 <single>, Watchers = account not
    # found
    def test_frame_11(self):
        self.bug.watchers = ["nobody"]
        self.assertEqual(self.notify(), [])

    # Technique: category partition - frame 12 <single>, Watchers = deactivated
    # account
    def test_frame_12(self):
        self.watcher.active = False
        self.assertEqual(self.notify(), [])

    # Technique: category partition - frame 13 <single>, Watchers = locked
    # account
    def test_frame_13(self):
        self.watcher.locked = True
        self.assertEqual(self.notify(), [])

    # Technique: category partition - frame 14 <single>, Watchers = cannot see
    # the private bug
    def test_frame_14(self):
        self.bug.private = True
        self.assertEqual(self.notify(), [])

    # Technique: category partition - frame 15 <single>, Watchers = several
    def test_frame_15(self):
        self.users["tom"] = User("tom", "hash", "tester")
        self.bug.watchers = ["sam", "jen", "tom"]
        self.assertEqual(self.recipients(), ["sam", "tom"])
        self.assertEqual(self.bug.history[0]["action"],
                         "Notifications created for comment_added: 2")

    # Technique: category partition - frame 16, Bug = exists, User account =
    # working, Event = assigned or deadline_overdue, Preferences = none set,
    # Bug severity = high or critical, Watchers = one working account
    def test_frame_16(self):
        self.bug.severity = "high"
        self.assertEqual(self.recipients("assigned"), ["sam"])

    # Technique: category partition - frame 17, Bug = exists, User account =
    # working, Event = assigned or deadline_overdue, Preferences = none set,
    # Bug severity = low or medium, Watchers = one working account
    def test_frame_17(self):
        self.assertEqual(self.recipients("assigned"), ["sam"])

    # Technique: category partition - frame 18, Bug = exists, User account =
    # working, Event = assigned or deadline_overdue, Preferences = bug is
    # muted, Bug severity = high or critical, Watchers = one working account
    def test_frame_18(self):
        self.bug.severity = "high"
        self.preferences["sam"] = {"muted_bugs": ["BUG-1"]}
        self.assertEqual(self.recipients("assigned"), ["sam"])

    # Technique: category partition - frame 19, Bug = exists, User account =
    # working, Event = assigned or deadline_overdue, Preferences = bug is
    # muted, Bug severity = low or medium, Watchers = one working account
    def test_frame_19(self):
        self.preferences["sam"] = {"muted_bugs": ["BUG-1"]}
        self.assertEqual(self.notify("assigned"), [])
        self.assertEqual(self.bug.history, [])

    # Technique: category partition - frame 20, Bug = exists, User account =
    # working, Event = assigned or deadline_overdue, Preferences = event is
    # turned off, Bug severity = high or critical, Watchers = one working
    # account
    def test_frame_20(self):
        self.bug.severity = "high"
        self.preferences["sam"] = {"events": ["created"]}
        self.assertEqual(self.recipients("assigned"), ["sam"])

    # Technique: category partition - frame 21, Bug = exists, User account =
    # working, Event = assigned or deadline_overdue, Preferences = event is
    # turned off, Bug severity = low or medium, Watchers = one working account
    def test_frame_21(self):
        self.preferences["sam"] = {"events": ["created"]}
        self.assertEqual(self.notify("assigned"), [])
        self.assertEqual(self.bug.history, [])

    # Technique: category partition - frame 22, Bug = exists, User account =
    # working, Event = assigned or deadline_overdue, Preferences = severity is
    # below the minimum, Bug severity = high or critical, Watchers = one
    # working account
    def test_frame_22(self):
        self.bug.severity = "high"
        self.preferences["sam"] = {"min_severity": "critical"}
        self.assertEqual(self.recipients("assigned"), ["sam"])

    # Technique: category partition - frame 23, Bug = exists, User account =
    # working, Event = assigned or deadline_overdue, Preferences = severity is
    # below the minimum, Bug severity = low or medium, Watchers = one working
    # account
    def test_frame_23(self):
        self.preferences["sam"] = {"min_severity": "critical"}
        self.assertEqual(self.notify("assigned"), [])
        self.assertEqual(self.bug.history, [])

    # Technique: category partition - frame 24, Bug = exists, User account =
    # working, Event = any other event, Preferences = none set, Bug severity =
    # high or critical, Watchers = one working account
    def test_frame_24(self):
        self.bug.severity = "high"
        self.assertEqual(self.recipients("comment_added"), ["sam"])

    # Technique: category partition - frame 25, Bug = exists, User account =
    # working, Event = any other event, Preferences = none set, Bug severity =
    # low or medium, Watchers = one working account
    def test_frame_25(self):
        self.assertEqual(self.recipients("comment_added"), ["sam"])

    # Technique: category partition - frame 26, Bug = exists, User account =
    # working, Event = any other event, Preferences = bug is muted, Bug
    # severity = high or critical, Watchers = one working account
    def test_frame_26(self):
        self.bug.severity = "high"
        self.preferences["sam"] = {"muted_bugs": ["BUG-1"]}
        self.assertEqual(self.notify("comment_added"), [])
        self.assertEqual(self.bug.history, [])

    # Technique: category partition - frame 27, Bug = exists, User account =
    # working, Event = any other event, Preferences = bug is muted, Bug
    # severity = low or medium, Watchers = one working account
    def test_frame_27(self):
        self.preferences["sam"] = {"muted_bugs": ["BUG-1"]}
        self.assertEqual(self.notify("comment_added"), [])
        self.assertEqual(self.bug.history, [])

    # Technique: category partition - frame 28, Bug = exists, User account =
    # working, Event = any other event, Preferences = event is turned off, Bug
    # severity = high or critical, Watchers = one working account
    def test_frame_28(self):
        self.bug.severity = "high"
        self.preferences["sam"] = {"events": ["created"]}
        self.assertEqual(self.notify("comment_added"), [])
        self.assertEqual(self.bug.history, [])

    # Technique: category partition - frame 29, Bug = exists, User account =
    # working, Event = any other event, Preferences = event is turned off, Bug
    # severity = low or medium, Watchers = one working account
    def test_frame_29(self):
        self.preferences["sam"] = {"events": ["created"]}
        self.assertEqual(self.notify("comment_added"), [])
        self.assertEqual(self.bug.history, [])

    # Technique: category partition - frame 30, Bug = exists, User account =
    # working, Event = any other event, Preferences = severity is below the
    # minimum, Bug severity = high or critical, Watchers = one working account
    def test_frame_30(self):
        self.bug.severity = "high"
        self.preferences["sam"] = {"min_severity": "critical"}
        self.assertEqual(self.notify("comment_added"), [])
        self.assertEqual(self.bug.history, [])

    # Technique: category partition - frame 31, Bug = exists, User account =
    # working, Event = any other event, Preferences = severity is below the
    # minimum, Bug severity = low or medium, Watchers = one working account
    def test_frame_31(self):
        self.preferences["sam"] = {"min_severity": "critical"}
        self.assertEqual(self.notify("comment_added"), [])
        self.assertEqual(self.bug.history, [])


if __name__ == "__main__":
    unittest.main()
