import unittest

from ji239042056.test.automation_rules_base import AutomationRulesBase


# The frames are numbered in the same order as the choices in
# apply_automation_rules.txt
class TestApplyRulesCategoryPartition(AutomationRulesBase):
    """US18 - category partition tests for apply_automation_rules."""

    # Technique: category partition - frame 1 <error>, Bug = not found
    def test_frame_1(self):
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.apply()

    # Technique: category partition - frame 2 <error>, Event = not in the list
    def test_frame_2(self):
        with self.assertRaisesRegex(ValueError, "Event is not valid"):
            self.apply("deleted")

    # Technique: category partition - frame 3 <single>, Rules = none
    def test_frame_3(self):
        self.assert_nothing_applied()

    # Technique: category partition - frame 4 <single>, Rules = disabled
    def test_frame_4(self):
        self.create()["enabled"] = False
        self.assert_nothing_applied()

    # Technique: category partition - frame 5 <single>, Rules = for a different
    # event
    def test_frame_5(self):
        self.create(event="created")
        self.assert_nothing_applied()

    # Technique: category partition - frame 6 <single>, Rules = sets off
    # another rule
    def test_frame_6(self):
        self.create("First", actions=[self.action("set_priority", "high")])
        self.create("Second", "priority_changed")
        self.assertEqual(self.results(),
                         ["Priority changed from low to high",
                          "Tag added: late"])

    # Technique: category partition - frame 7 <single>, Rules = sets itself off
    # again
    def test_frame_7(self):
        self.create(event="comment_added",
                    actions=[self.action("add_comment", "Hello")])
        self.assertEqual(self.results("comment_added"),
                         ["Comment added: Hello"])

    # Technique: category partition - frame 8 <single>, Rules = more than 10
    # that match
    def test_frame_8(self):
        for number in range(11):
            self.create(str(number),
                        actions=[self.action("add_tag", str(number))])
        self.assertEqual(len(self.apply()), 10)
        self.assertEqual(self.bug.history[-1]["action"],
                         "Automation stopped at the limit of 10 rules")

    # Technique: category partition - frame 9 <single>, Conditions = not met
    def test_frame_9(self):
        self.create(conditions=[self.condition(value="high")])
        self.assert_nothing_applied()

    # Technique: category partition - frame 10 <single>, Action = escalate past
    # the highest priority
    def test_frame_10(self):
        self.bug.priority = "urgent"
        self.create(actions=[self.action("set_priority", "escalate")])
        self.assert_nothing_applied()

    # Technique: category partition - frame 11 <single>, Action = assign to
    # somebody who is not a developer
    def test_frame_11(self):
        self.create(actions=[self.action("assign_to", "tom")])
        self.assert_nothing_applied()

    # Technique: category partition - frame 12 <single>, Action = add a tag the
    # bug already has
    def test_frame_12(self):
        self.bug.tags = ["LATE"]
        self.create()
        self.assert_nothing_applied()

    # Technique: category partition - frame 13 <single>, Action = comment on a
    # closed bug
    def test_frame_13(self):
        self.bug.status = "Closed"
        self.create(actions=[self.action("add_comment", "Hello")])
        self.assert_nothing_applied()

    # Technique: category partition - frame 14 <single>, Action = notify an
    # assignee when there is nobody
    def test_frame_14(self):
        self.create(actions=[self.action("notify", "assignee")])
        self.assert_nothing_applied()

    # Technique: category partition - frame 15, Bug = exists, Event = in the
    # list, Rules = one that matches, Conditions = none, Action = set a new
    # priority
    def test_frame_15(self):
        self.create(actions=[self.action("set_priority", "high")])
        self.assertEqual(self.results(), ["Priority changed from low to high"])
        self.assertEqual(self.bug.priority, "high")

    # Technique: category partition - frame 16, Bug = exists, Event = in the
    # list, Rules = one that matches, Conditions = none, Action = assign to a
    # working developer
    def test_frame_16(self):
        self.create(actions=[self.action("assign_to", "dev")])
        self.assertEqual(self.results(), ["Assigned to dev"])
        self.assertEqual(self.bug.assignee, "dev")

    # Technique: category partition - frame 17, Bug = exists, Event = in the
    # list, Rules = one that matches, Conditions = none, Action = add a new tag
    def test_frame_17(self):
        self.create(actions=[self.action("add_tag", "late")])
        self.assertEqual(self.results(), ["Tag added: late"])
        self.assertEqual(self.bug.tags, ["late"])

    # Technique: category partition - frame 18, Bug = exists, Event = in the
    # list, Rules = one that matches, Conditions = none, Action = add a comment
    def test_frame_18(self):
        self.create(actions=[self.action("add_comment", "Hello")])
        self.assertEqual(self.results(), ["Comment added: Hello"])
        self.assertEqual(self.bug.comments[0].text, "Hello")

    # Technique: category partition - frame 19, Bug = exists, Event = in the
    # list, Rules = one that matches, Conditions = none, Action = notify
    # somebody
    def test_frame_19(self):
        self.create(actions=[self.action("notify", "reporter")])
        self.assertEqual(self.results(),
                         ["Notifications created for reporter: 1"])
        self.assertEqual(len(self.bug.history), 1)

    # Technique: category partition - frame 20, Bug = exists, Event = in the
    # list, Rules = one that matches, Conditions = met, Action = set a new
    # priority
    def test_frame_20(self):
        self.create(conditions=[self.condition()],
                    actions=[self.action("set_priority", "high")])
        self.assertEqual(self.results(), ["Priority changed from low to high"])
        self.assertEqual(self.bug.priority, "high")

    # Technique: category partition - frame 21, Bug = exists, Event = in the
    # list, Rules = one that matches, Conditions = met, Action = assign to a
    # working developer
    def test_frame_21(self):
        self.create(conditions=[self.condition()],
                    actions=[self.action("assign_to", "dev")])
        self.assertEqual(self.results(), ["Assigned to dev"])
        self.assertEqual(self.bug.assignee, "dev")

    # Technique: category partition - frame 22, Bug = exists, Event = in the
    # list, Rules = one that matches, Conditions = met, Action = add a new tag
    def test_frame_22(self):
        self.create(conditions=[self.condition()],
                    actions=[self.action("add_tag", "late")])
        self.assertEqual(self.results(), ["Tag added: late"])
        self.assertEqual(self.bug.tags, ["late"])

    # Technique: category partition - frame 23, Bug = exists, Event = in the
    # list, Rules = one that matches, Conditions = met, Action = add a comment
    def test_frame_23(self):
        self.create(conditions=[self.condition()],
                    actions=[self.action("add_comment", "Hello")])
        self.assertEqual(self.results(), ["Comment added: Hello"])
        self.assertEqual(self.bug.comments[0].text, "Hello")

    # Technique: category partition - frame 24, Bug = exists, Event = in the
    # list, Rules = one that matches, Conditions = met, Action = notify
    # somebody
    def test_frame_24(self):
        self.create(conditions=[self.condition()],
                    actions=[self.action("notify", "reporter")])
        self.assertEqual(self.results(),
                         ["Notifications created for reporter: 1"])
        self.assertEqual(len(self.bug.history), 1)


if __name__ == "__main__":
    unittest.main()
