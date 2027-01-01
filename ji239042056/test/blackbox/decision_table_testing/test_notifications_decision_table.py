import unittest
from itertools import product

from ji239042056.test.notifications_base import NotificationsBase

# "Always notify" means the bug is high or critical and the event is
# deadline_overdue or assigned.

BOTH = [True, False]


class TestNotificationsDecisionTable(NotificationsBase):
    """US17 - decision table tests for the preference combinations."""

    def check_rule(self, notified, mute_all, always, muted, enabled, met):
        # each argument is a list of the values to use for that condition, so
        # "any" is tested with both
        for values in product(mute_all, always, muted, enabled, met):
            with self.subTest(values=values):
                self.setUp()
                event = self.set_conditions(*values)
                expected = ["sam"] if notified else []
                self.assertEqual(self.recipients(event), expected)
                self.assertEqual(len(self.bug.history), len(expected))

    def set_conditions(self, mute_all, always, muted, enabled, met):
        # a high bug is used so that the event decides "always notify"
        self.bug.severity = "high"
        event = "assigned" if always else "resolved"
        self.preferences = {"sam": {
            "mute_all": mute_all,
            "muted_bugs": ["BUG-1"] if muted else ["BUG-2"],
            "events": [event] if enabled else ["created"],
            "min_severity": "high" if met else "critical"}}
        return event

    # Technique: decision table - R1, mute all stops everything
    def test_rule_1(self):
        self.check_rule(False, [True], BOTH, BOTH, BOTH, BOTH)

    # Technique: decision table - R2, always notify ignores the other
    # preferences
    def test_rule_2(self):
        self.check_rule(True, [False], [True], BOTH, BOTH, BOTH)

    # Technique: decision table - R3, the bug is muted
    def test_rule_3(self):
        self.check_rule(False, [False], [False], [True], BOTH, BOTH)

    # Technique: decision table - R4, the event is not enabled
    def test_rule_4(self):
        self.check_rule(False, [False], [False], [False], [False], BOTH)

    # Technique: decision table - R5, the severity is below the minimum
    def test_rule_5(self):
        self.check_rule(False, [False], [False], [False], [True], [False])

    # Technique: decision table - R6, every preference allows it
    def test_rule_6(self):
        self.check_rule(True, [False], [False], [False], [True], [True])

    # Technique: decision table - the "always notify" condition, for every
    # severity and event when the bug is muted
    def test_always_notify_condition(self):
        for severity, event in product(
                ["low", "medium", "high", "critical"],
                ["created", "status_changed", "assigned", "comment_added",
                 "priority_changed", "deadline_overdue", "resolved"]):
            with self.subTest(severity=severity, event=event):
                self.bug.severity = severity
                self.preferences = {"sam": {"muted_bugs": ["BUG-1"]}}
                always = (severity in ["high", "critical"]
                          and event in ["assigned", "deadline_overdue"])
                self.assertEqual(self.recipients(event),
                                 ["sam"] if always else [])


if __name__ == "__main__":
    unittest.main()
