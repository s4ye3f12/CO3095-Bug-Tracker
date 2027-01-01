import json
import unittest

from ji239042056.test.notifications_base import NotificationsBase
from source.models import User

EVENTS = ["created", "status_changed", "assigned", "comment_added",
          "priority_changed", "deadline_overdue", "resolved"]


class TestNotificationsPartitions(NotificationsBase):
    """US17 - equivalence partitioning tests for manage_notifications."""

    # Technique: equivalence partitioning - each valid event type, with the
    # default preferences
    def test_valid_events(self):
        messages = ["was created", "has a new status", "was assigned",
                    "has a new comment", "has a new priority",
                    "is past its deadline", "was resolved"]
        for event, message in zip(EVENTS, messages):
            with self.subTest(event=event):
                self.setUp()
                notifications = self.notify(event)
                self.assertEqual(len(notifications), 1)
                notification = notifications[0]
                self.assertEqual(set(notification),
                                 {"recipient", "bug_id", "event", "message",
                                  "created_at"})
                self.assertEqual(notification["recipient"], "sam")
                self.assertEqual(notification["bug_id"], "BUG-1")
                self.assertEqual(notification["event"], event)
                self.assertEqual(notification["message"],
                                 "BUG-1 (Login fails) " + message)

    # Technique: equivalence partitioning - invalid event types
    def test_invalid_events(self):
        for event in ["deleted", "Created", "", None]:
            with self.subTest(event=event):
                self.assert_rejected("Event is not valid", event)

    # Technique: equivalence partitioning - each event type when it is the
    # only one enabled, and when it is the only one not enabled
    def test_enabled_events(self):
        for event in EVENTS:
            with self.subTest(event=event):
                others = [other for other in EVENTS if other != event]
                self.preferences = {"sam": {"events": [event]}}
                self.assertEqual(self.recipients(event), ["sam"])
                self.preferences = {"sam": {"events": others}}
                self.assertEqual(self.recipients(event), [])

    # Technique: equivalence partitioning - invalid acting users
    def test_invalid_users(self):
        self.user.active = False
        self.assert_rejected("deactivated")
        self.user.active = True
        self.user.locked = True
        self.assert_rejected("locked")
        self.user = None
        self.assert_rejected("User not found")

    # Technique: equivalence partitioning - bug that does not exist
    def test_missing_bug(self):
        self.bug = None
        self.assert_rejected("Bug not found")

    # Technique: equivalence partitioning - watchers who are never notified,
    # even for an event that ignores the other preferences
    def test_watchers_who_are_skipped(self):
        self.bug.severity = "critical"
        self.users["off"] = User("off", "hash", "tester")
        self.users["off"].active = False
        self.users["shut"] = User("shut", "hash", "tester")
        self.users["shut"].locked = True
        self.bug.watchers = ["jen", "off", "shut", "deleted", "sam"]
        self.assertEqual(self.recipients("assigned"), ["sam"])

    # Technique: equivalence partitioning - who can see a private bug
    def test_private_bug(self):
        cases = [("tester", None, False),
                 ("developer", None, False),
                 ("team member", None, False),
                 ("tester", "reporter", True),
                 ("developer", "assignee", True),
                 ("project manager", None, True),
                 ("admin", None, True)]
        for role, link, visible in cases:
            with self.subTest(role=role, link=link):
                self.setUp()
                self.bug.private = True
                self.bug.severity = "critical"
                self.watcher.role = role
                if link is not None:
                    setattr(self.bug, link, "sam")
                expected = ["sam"] if visible else []
                self.assertEqual(self.recipients("assigned"), expected)

    # Technique: equivalence partitioning - no preferences at all, none for
    # this watcher, and only some of them set
    def test_default_preferences(self):
        self.bug.severity = "low"
        for preferences in [None, {}, {"tom": {"mute_all": True}},
                            {"sam": {}}, {"sam": {"muted_bugs": ["BUG-2"]}}]:
            with self.subTest(preferences=preferences):
                self.preferences = preferences
                self.assertEqual(self.recipients(), ["sam"])

    # Technique: equivalence partitioning - preferences with invalid values
    def test_invalid_preferences(self):
        self.preferences = {"sam": {"min_severity": "huge"}}
        self.assert_rejected("Minimum severity is not valid for sam")
        self.preferences = {"sam": {"events": ["created", "deleted"]}}
        self.assert_rejected("Enabled events are not valid for sam")

    # Technique: equivalence partitioning - each watcher has their own
    # preferences
    def test_different_preferences(self):
        for name in ["amy", "bob"]:
            self.users[name] = User(name, "hash", "tester")
            self.bug.watchers.append(name)
        self.preferences = {"amy": {"mute_all": True},
                            "bob": {"events": ["comment_added"]}}
        self.assertEqual(self.recipients("comment_added"), ["sam", "bob"])
        self.assertEqual(self.recipients("resolved"), ["sam"])

    # Technique: equivalence partitioning - history when somebody is notified
    def test_history_added(self):
        notifications = self.notify("resolved")
        self.assertEqual(self.bug.history,
                         [{"action": "Notifications created for resolved: 1",
                           "user": "jen",
                           "time": notifications[0]["created_at"]}])

    # Technique: equivalence partitioning - history when nobody is notified
    def test_history_not_added(self):
        self.preferences = {"sam": {"mute_all": True}}
        self.assertEqual(self.notify(), [])
        self.assertEqual(self.bug.history, [])

    # Technique: equivalence partitioning - notifications can be saved to JSON
    def test_notifications_after_json(self):
        notifications = self.notify()
        self.assertEqual(json.loads(json.dumps(notifications)), notifications)


if __name__ == "__main__":
    unittest.main()
