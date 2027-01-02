import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.assign_bug_base import AssignBugBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestAssignBugMutation(AssignBugBase):
    """US13 - mutation testing tests for assign_bug."""

    # Technique: mutation testing - ROR, 'bug is None' changed to 'is not None'
    def test_bug_check(self):
        self.bug = None
        with self.assertRaisesRegex(ValueError, "Bug not found"):
            self.assign()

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
        self.assert_assigned("amy")

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the role
    # check
    def test_role_check(self):
        self.user.role = "developer"
        self.assert_rejected("Your role cannot")

    # Technique: mutation testing - ROR, 'best[0] >= MAX_WORKLOAD' changed to
    # '>', '<' or '==', and UOI, 5 changed to 4 or 6
    def test_maximum_workload(self):
        del self.users["ben"]
        self.give_work("amy", 4)
        self.assert_assigned("amy")
        self.bug.assignee = None
        self.give_work("amy", 1)
        self.assert_rejected("maximum workload")
        self.give_work("amy", 1)
        self.assert_rejected("maximum workload")

    # Technique: mutation testing - COR, 'and' changed to 'or' in the workload
    # check, and ROR, 'not in' changed to 'in'
    def test_high_priority_allowed(self):
        self.give_work("amy", 5)
        self.give_work("ben", 5)
        self.bug.priority = "urgent"
        self.assert_assigned("amy")

    # Technique: mutation testing - AOR, 'workload + 1' or 'high_priority + 1'
    # changed to '-', '*' or '/', and UOI on the counters
    def test_counters(self):
        self.give_work("amy", 2, "high")
        self.give_work("amy", 1, "low")
        self.assertEqual(self.workload("amy"), (3, 2))

    # Technique: mutation testing - COR, 'or' changed to 'and' when bugs are
    # skipped, and ROR, '==' or '!=' changed
    def test_bugs_skipped(self):
        self.bug.assignee = "amy"
        self.give_work("ben", 1)
        self.give_work("amy", 1, "low", "Resolved")
        self.assertEqual(self.workload("amy"), (0, 0))
        self.assertEqual(self.workload("ben"), (1, 0))

    def workload(self, username):
        return BugWorkflow.count_workload(username, self.bug, self.bugs)

    # Technique: mutation testing - COR, an 'and' changed to 'or' or a 'not'
    # removed in find_candidates, and ROR, '==' changed to '!='
    def test_candidates(self):
        self.users["amy"].active = False
        self.users["ben"].locked = True
        self.add_user("tom", "tester")
        self.add_user("zoe")
        self.assertEqual(BugWorkflow.find_candidates(
            self.users, "General", {}), ["zoe"])

    # Technique: mutation testing - COR, 'if matching' changed to 'if not
    # matching', and ROR, 'in' changed to 'not in'
    def test_component(self):
        self.assert_assigned("ben", {"ben": ["General"]})
        self.assert_assigned("amy", {"ben": ["Login"]})

    # Technique: mutation testing - ABS, a workload in the ranking changed to a
    # negative number, so the busiest developer is picked
    def test_least_work_first(self):
        self.give_work("amy", 2)
        self.give_work("ben", 1, "high")
        self.assert_assigned("ben")

    # Technique: mutation testing - ABS, the high priority count changed to a
    # negative number or 0
    def test_fewest_high_priority(self):
        self.give_work("amy", 1, "high")
        self.give_work("ben", 1, "low")
        self.assert_assigned("ben")

    # Technique: mutation testing - ROR, 'in' changed to 'not in' for finished
    # bugs, and COR, a 'not' removed from the users and candidates checks
    def test_other_checks(self):
        self.bug.status = "Closed"
        self.assert_rejected("when it is Closed")
        self.bug.status = "Open"
        self.users = {}
        self.assert_rejected("There are no users")
        self.users = {"jen": self.user}
        self.assert_rejected("No developer is available")


if __name__ == "__main__":
    unittest.main()
