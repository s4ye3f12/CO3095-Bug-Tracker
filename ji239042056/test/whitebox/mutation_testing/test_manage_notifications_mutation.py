import unittest

from ji239042056.test.notifications_base import NotificationsBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestManageNotificationsMutation(NotificationsBase):
    """US17 - mutation testing tests for manage_notifications."""

    # Technique: mutation testing - ROR, 'bug is None' changed to 'is not None'
    def test_bug_check(self):
        self.bug = None
        self.assert_rejected("Bug not found")

    # Technique: mutation testing - COR, a 'not' is added to or removed from
    # each user check, and ROR, 'is None' changed to 'is not None'
    def test_user_checks(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found")
        self.user = user
        user.active = False
        self.assert_rejected("deactivated")
        user.active = True
        user.locked = True
        self.assert_rejected("locked")
        user.locked = False
        self.assertEqual(self.recipients(), ["sam"])

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the
    # event, and 'is None' changed to 'is not None' for the preferences
    def test_event_and_preferences(self):
        self.assert_rejected("Event is not valid", "deleted")
        self.preferences["sam"] = {"mute_all": True}
        self.assertEqual(self.recipients(), [])
        self.preferences = None
        self.assertEqual(self.recipients(), ["sam"])

    # Technique: mutation testing - ROR, 'SEVERITIES.index(...) >= ...' changed
    # to '>', '<=' or '==', and ABS or UOI on either position
    def test_minimum_severity(self):
        for severity, expected in [("low", []), ("medium", ["sam"]),
                                   ("high", ["sam"])]:
            with self.subTest(severity=severity):
                self.bug.severity = severity
                self.preferences["sam"] = {"min_severity": "medium"}
                self.assertEqual(self.recipients(), expected)
        self.bug.severity = "low"
        self.preferences["sam"] = {"min_severity": "low"}
        self.assertEqual(self.recipients(), ["sam"])

    # Technique: mutation testing - COR, 'and' changed to 'or' in the serious
    # bug check, and ROR, 'in' changed to 'not in'
    def test_serious_bugs(self):
        self.preferences["sam"] = {"events": []}
        self.assertEqual(self.recipients("assigned"), [])
        self.bug.severity = "high"
        self.assertEqual(self.recipients("created"), [])
        self.assertEqual(self.recipients("assigned"), ["sam"])

    # Technique: mutation testing - COR, 'or' changed to 'and' or a 'not'
    # removed in can_be_notified, and ROR, '==' changed to '!='
    def test_watchers(self):
        self.bug.watchers = ["nobody", "jen"]
        self.assertEqual(self.recipients(), [])
        self.bug.watchers = ["sam"]
        self.watcher.active = False
        self.assertEqual(self.recipients(), [])
        self.watcher.active = True
        self.watcher.locked = True
        self.assertEqual(self.recipients(), [])

    # Technique: mutation testing - COR, a 'not' added to the mute check, and
    # ROR, 'in' changed to 'not in' for muted bugs or 'not in' to 'in' for
    # events
    def test_preferences(self):
        for settings, expected in [({"mute_all": True}, []),
                                   ({"muted_bugs": ["BUG-1"]}, []),
                                   ({"muted_bugs": ["BUG-2"]}, ["sam"]),
                                   ({"events": ["created"]}, []),
                                   ({"events": ["comment_added"]}, ["sam"])]:
            with self.subTest(settings=settings):
                self.preferences["sam"] = settings
                self.assertEqual(self.recipients(), expected)

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for both
    # checks in read_preferences
    def test_damaged_preferences(self):
        self.preferences["sam"] = {"min_severity": "huge"}
        self.assert_rejected("Minimum severity is not valid")
        self.preferences["sam"] = {"events": ["deleted"]}
        self.assert_rejected("Enabled events are not valid")

    # Technique: mutation testing - COR, 'if notifications' changed to 'if not
    # notifications'
    def test_history(self):
        self.notify()
        self.assertEqual(self.bug.history[0]["action"],
                         "Notifications created for comment_added: 1")
        self.bug.history.clear()
        self.bug.watchers = []
        self.notify()
        self.assertEqual(self.bug.history, [])


if __name__ == "__main__":
    unittest.main()
