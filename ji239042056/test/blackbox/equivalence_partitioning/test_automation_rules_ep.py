import json
import unittest

from ji239042056.test.automation_rules_base import AutomationRulesBase


class TestCreateRulePartitions(AutomationRulesBase):
    """US18 - equivalence partitioning tests for create_automation_rule."""

    # Technique: equivalence partitioning - a valid rule is returned and saved
    def test_valid_rule(self):
        rule = self.create(" Escalate ", conditions=[self.condition()],
                           actions=[self.action("set_priority", "escalate")])
        self.assertEqual(rule, {
            "name": "Escalate",
            "event": "deadline_overdue",
            "conditions": [{"field": "priority", "operator": "==",
                            "value": "low"}],
            "actions": [{"type": "set_priority", "value": "escalate"}],
            "enabled": True})
        self.assertEqual(self.rules, [rule])

    # Technique: equivalence partitioning - every role, valid and invalid
    def test_roles(self):
        for role in ["project manager", "admin"]:
            with self.subTest(role=role):
                self.user.role = role
                self.assertEqual(self.create(role)["name"], role)
        for role in ["team member", "tester", "developer", "guest"]:
            with self.subTest(role=role):
                self.user.role = role
                self.assert_create_error("Your role cannot create", name=role)

    # Technique: equivalence partitioning - invalid accounts
    def test_invalid_accounts(self):
        self.user.active = False
        self.assert_create_error("deactivated")
        self.user.active = True
        self.user.locked = True
        self.assert_create_error("locked")
        self.user = None
        self.assert_create_error("User not found")

    # Technique: equivalence partitioning - missing names and repeated names
    def test_invalid_names(self):
        for name in [None, "", "   "]:
            with self.subTest(name=name):
                self.assert_create_error("Rule name is required", name=name)
        self.create("Escalate")
        for name in ["Escalate", "ESCALATE", " escalate "]:
            with self.subTest(name=name):
                self.assert_create_error("already exists", name=name)

    # Technique: equivalence partitioning - valid and invalid events
    def test_events(self):
        for event in ["created", "status_changed", "assigned",
                      "comment_added", "priority_changed", "deadline_overdue",
                      "resolved"]:
            with self.subTest(event=event):
                self.assertEqual(self.create(event, event)["event"], event)
        for event in ["deleted", "Created", "", None]:
            with self.subTest(event=event):
                self.assert_create_error("Event is not valid", event=event)

    # Technique: equivalence partitioning - a valid value for every field with
    # every operator
    def test_valid_conditions(self):
        values = {"priority": "urgent", "severity": "critical",
                  "status": "In Progress", "component": "General",
                  "assignee": "dev"}
        for field, value in values.items():
            for operator in ["==", "!=", "in", "not in"]:
                with self.subTest(field=field, operator=operator):
                    if operator in ["in", "not in"]:
                        condition = self.condition(field, operator, [value])
                    else:
                        condition = self.condition(field, operator, value)
                    rule = self.create(field + operator,
                                       conditions=[condition])
                    self.assertEqual(rule["conditions"], [condition])

    # Technique: equivalence partitioning - each part of a condition invalid
    def test_invalid_conditions(self):
        cases = [(("title", "==", "x"), "field is not valid"),
                 ((None, "==", "x"), "field is not valid"),
                 (("priority", ">", "low"), "operator is not valid"),
                 (("priority", "==", None), "value is required"),
                 (("component", "==", " "), "value is required"),
                 (("priority", "==", "huge"), "not a valid priority"),
                 (("severity", "==", "urgent"), "not a valid severity"),
                 (("status", "in", ["Open", "Done"]), "not a valid status"),
                 (("priority", "==", ["low"]), "value is required"),
                 (("priority", "in", "low"), "needs a list"),
                 (("priority", "not in", []), "needs a list")]
        for condition, message in cases:
            with self.subTest(condition=condition):
                self.assert_create_error(
                    message, conditions=[self.condition(*condition)])

    # Technique: equivalence partitioning - a valid value for every action
    def test_valid_actions(self):
        actions = [self.action("set_priority", "urgent"),
                   self.action("set_priority", "escalate"),
                   self.action("assign_to", "dev"),
                   self.action("add_tag", "late"),
                   self.action("add_comment", "Please check"),
                   self.action("notify", "reporter"),
                   self.action("notify", "assignee"),
                   self.action("notify", "watchers")]
        self.assertEqual(self.create(actions=actions)["actions"], actions)

    # Technique: equivalence partitioning - invalid actions
    def test_invalid_actions(self):
        cases = [(("delete", "x"), "Action is not valid"),
                 ((None, "x"), "Action is not valid"),
                 (("set_priority", "critical"), "Priority is not valid"),
                 (("notify", "everyone"), "Notify must be")]
        for action_type in ["set_priority", "assign_to", "add_tag",
                            "add_comment", "notify"]:
            cases.append(((action_type, " "), "value is required"))
            cases.append(((action_type, None), "value is required"))
        for action, message in cases:
            with self.subTest(action=action):
                self.assert_create_error(message,
                                         actions=[self.action(*action)])


class TestApplyRulesPartitions(AutomationRulesBase):
    """US18 - equivalence partitioning tests for apply_automation_rules."""

    # Technique: equivalence partitioning - each type of valid action
    def test_each_action(self):
        self.create(actions=[self.action("set_priority", "high"),
                             self.action("assign_to", "dev"),
                             self.action("add_tag", "late"),
                             self.action("add_comment", "Please check"),
                             self.action("notify", "reporter")])
        applied = self.apply()
        self.assertEqual(
            [(entry["rule"], entry["action"], entry["result"])
             for entry in applied],
            [("Rule", "set_priority", "Priority changed from low to high"),
             ("Rule", "assign_to", "Assigned to dev"),
             ("Rule", "add_tag", "Tag added: late"),
             ("Rule", "add_comment", "Comment added: Please check"),
             ("Rule", "notify", "Notifications created for reporter: 1")])
        self.assertEqual(self.bug.priority, "high")
        self.assertEqual(self.bug.assignee, "dev")
        self.assertEqual(self.bug.tags, ["late"])
        comment = self.bug.comments[0]
        self.assertEqual((comment.comment_id, comment.author, comment.text),
                         ("BUG-1-C1", "automation", "Please check"))

    # Technique: equivalence partitioning - every action is in the history
    def test_history(self):
        self.create(actions=[self.action(), self.action("assign_to", "dev")])
        self.apply()
        self.assertEqual([entry["action"] for entry in self.bug.history],
                         ["Tag added: late", "Assigned to dev"])
        for entry in self.bug.history:
            self.assertEqual(entry["user"], "automation")
            self.assertEqual(entry["rule"], "Rule")
            self.assertIn("time", entry)

    # Technique: equivalence partitioning - bug that does not exist and
    # invalid events
    def test_invalid_inputs(self):
        for event in ["deleted", "", None]:
            with self.subTest(event=event):
                with self.assertRaisesRegex(ValueError, "Event is not valid"):
                    self.apply(event)
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.apply()

    # Technique: equivalence partitioning - rules that should not run
    def test_rules_that_do_not_run(self):
        self.create("Other event", "created")
        self.create("Disabled")["enabled"] = False
        self.assert_nothing_applied()

    # Technique: equivalence partitioning - each operator, true and false
    def test_operators(self):
        cases = [("==", "low", True), ("==", "high", False),
                 ("!=", "high", True), ("!=", "low", False),
                 ("in", ["low", "high"], True), ("in", ["high"], False),
                 ("not in", ["high"], True), ("not in", ["low"], False)]
        for operator, value, runs in cases:
            with self.subTest(operator=operator, value=value):
                self.setUp()
                self.create(conditions=[self.condition("priority", operator,
                                                       value)])
                self.assertEqual(len(self.apply()), 1 if runs else 0)

    # Technique: equivalence partitioning - a condition on each field
    def test_fields(self):
        values = {"priority": "low", "severity": "high", "status": "Open",
                  "component": "General", "assignee": "unassigned"}
        for field, value in values.items():
            with self.subTest(field=field):
                self.setUp()
                self.create(conditions=[self.condition(field, "==", value)])
                self.assertEqual(self.results(), ["Tag added: late"])

    # Technique: equivalence partitioning - people who cannot be assigned
    def test_invalid_assignees(self):
        for change in ["missing", "tester", "inactive", "locked"]:
            with self.subTest(change=change):
                self.setUp()
                self.create(actions=[self.action("assign_to", "dev")])
                if change == "missing":
                    del self.users["dev"]
                elif change == "tester":
                    self.users["dev"].role = "tester"
                elif change == "inactive":
                    self.users["dev"].active = False
                else:
                    self.users["dev"].locked = True
                self.assert_nothing_applied()

    # Technique: equivalence partitioning - statuses that stop an action
    def test_finished_bugs(self):
        cases = [("Resolved", "assign_to", "dev", False),
                 ("Closed", "assign_to", "dev", False),
                 ("Reopened", "assign_to", "dev", True),
                 ("Resolved", "add_comment", "Hello", True),
                 ("Closed", "add_comment", "Hello", False)]
        for status, action_type, value, allowed in cases:
            with self.subTest(status=status, action=action_type):
                self.setUp()
                self.bug.status = status
                self.create(actions=[self.action(action_type, value)])
                self.assertEqual(len(self.apply()), 1 if allowed else 0)

    # Technique: equivalence partitioning - who gets a notification
    def test_notify(self):
        self.bug.assignee = "dev"
        self.bug.watchers = ["sam", "jen", "deleted"]
        for target, expected in [("reporter", ["tom"]), ("assignee", ["dev"]),
                                 ("watchers", ["sam", "jen"])]:
            with self.subTest(target=target):
                self.rules = []
                self.create(actions=[self.action("notify", target)])
                notifications = self.apply()[0]["notifications"]
                self.assertEqual([item["recipient"]
                                  for item in notifications], expected)
                self.assertEqual(notifications[0]["bug_id"], "BUG-1")
                self.assertEqual(notifications[0]["event"],
                                 "deadline_overdue")
                self.assertEqual(notifications[0]["message"],
                                 "BUG-1 (Login fails) is past its deadline")
                self.assertIn("created_at", notifications[0])

    # Technique: equivalence partitioning - a private bug stays hidden from
    # watchers who cannot see it
    def test_notify_private_bug(self):
        self.bug.private = True
        self.bug.watchers = ["sam", "jen"]
        self.create(actions=[self.action("notify", "watchers")])
        self.assertEqual([item["recipient"]
                          for item in self.apply()[0]["notifications"]],
                         ["jen"])

    # Technique: equivalence partitioning - a change made by one rule sets off
    # a rule for a different event
    def test_chained_rules(self):
        self.create("Tell", "priority_changed",
                    [self.condition("priority", "==", "medium")],
                    [self.action("add_comment", "Priority raised")])
        self.create("Tag", "comment_added")
        self.create("Escalate",
                    actions=[self.action("set_priority", "escalate")])
        self.assertEqual([entry["rule"] for entry in self.apply()],
                         ["Escalate", "Tell", "Tag"])

    # Technique: equivalence partitioning - a skipped action does not stop the
    # other actions
    def test_skipped_action(self):
        self.create(actions=[self.action("assign_to", "nobody"),
                             self.action()])
        self.assertEqual(self.results(), ["Tag added: late"])

    # Technique: equivalence partitioning - rules and results can be saved to
    # JSON, and the rules still work after loading
    def test_json(self):
        self.create(conditions=[self.condition("status", "in", ["Open"])],
                    actions=[self.action("notify", "reporter")])
        self.rules = json.loads(json.dumps(self.rules))
        applied = self.apply()
        self.assertEqual(len(applied), 1)
        self.assertEqual(json.loads(json.dumps(applied)), applied)


if __name__ == "__main__":
    unittest.main()
