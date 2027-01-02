import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.assign_bug_base import AssignBugBase


# There is no maximum for these loops, so n = 5 is used.
class TestAssignBugLoops(AssignBugBase):
    """US13 - loop testing tests for assign_bug."""

    def names(self, count):
        return ["dev" + str(number) for number in range(count)]

    def check_users(self, count):
        self.users = {}
        for name in self.names(count):
            self.add_user(name)
        self.assertEqual(BugWorkflow.find_candidates(
            self.users, "General", {}), self.names(count))

    def check_eligible(self, count):
        # every developer is on the component except the one who isn't there
        self.users = {"jen": self.user}
        components = {"other": ["General"]}
        for name in self.names(count):
            self.add_user(name)
            components[name] = ["General"]
        self.assertEqual(BugWorkflow.find_candidates(
            self.users, "General", components), self.names(count))

    def check_bugs(self, count):
        self.bugs = {}
        self.give_work("amy", count, "high")
        self.bug.bug_id = "BUG-0"
        self.assertEqual(BugWorkflow.count_workload(
            "amy", self.bug, self.bugs), (count, count))

    def check_candidates(self, count):
        self.users = {"jen": self.user}
        for name in self.names(count):
            self.add_user(name)
        # the last developer has the least work
        for name in self.names(count)[:-1]:
            self.give_work(name, 1)
        if count == 0:
            self.assert_rejected("No developer is available")
        else:
            self.assert_assigned("dev" + str(count - 1))

    # Technique: loop testing - users loop in find_candidates, skipped
    def test_users_skip(self):
        self.check_users(0)

    # Technique: loop testing - users loop in find_candidates, 1 iteration
    def test_users_one(self):
        self.check_users(1)

    # Technique: loop testing - users loop in find_candidates, 2 iterations
    def test_users_two(self):
        self.check_users(2)

    # Technique: loop testing - users loop in find_candidates, n - 1 = 4
    # iterations
    def test_users_n_minus_1(self):
        self.check_users(4)

    # Technique: loop testing - users loop in find_candidates, n = 5 iterations
    def test_users_n(self):
        self.check_users(5)

    # Technique: loop testing - users loop in find_candidates, n + 1 = 6
    # iterations
    def test_users_n_plus_1(self):
        self.check_users(6)

    # Technique: loop testing - eligible developers loop in find_candidates,
    # skipped
    def test_eligible_skip(self):
        self.check_eligible(0)

    # Technique: loop testing - eligible developers loop in find_candidates, 1
    # iteration
    def test_eligible_one(self):
        self.check_eligible(1)

    # Technique: loop testing - eligible developers loop in find_candidates, 2
    # iterations
    def test_eligible_two(self):
        self.check_eligible(2)

    # Technique: loop testing - eligible developers loop in find_candidates, n
    # - 1 = 4 iterations
    def test_eligible_n_minus_1(self):
        self.check_eligible(4)

    # Technique: loop testing - eligible developers loop in find_candidates, n
    # = 5 iterations
    def test_eligible_n(self):
        self.check_eligible(5)

    # Technique: loop testing - eligible developers loop in find_candidates, n
    # + 1 = 6 iterations
    def test_eligible_n_plus_1(self):
        self.check_eligible(6)

    # Technique: loop testing - bugs loop in count_workload, skipped
    def test_bugs_skip(self):
        self.check_bugs(0)

    # Technique: loop testing - bugs loop in count_workload, 1 iteration
    def test_bugs_one(self):
        self.check_bugs(1)

    # Technique: loop testing - bugs loop in count_workload, 2 iterations
    def test_bugs_two(self):
        self.check_bugs(2)

    # Technique: loop testing - bugs loop in count_workload, n - 1 = 4
    # iterations
    def test_bugs_n_minus_1(self):
        self.check_bugs(4)

    # Technique: loop testing - bugs loop in count_workload, n = 5 iterations
    def test_bugs_n(self):
        self.check_bugs(5)

    # Technique: loop testing - bugs loop in count_workload, n + 1 = 6
    # iterations
    def test_bugs_n_plus_1(self):
        self.check_bugs(6)

    # Technique: loop testing - candidates loop in assign_bug, skipped
    def test_candidates_skip(self):
        self.check_candidates(0)

    # Technique: loop testing - candidates loop in assign_bug, 1 iteration
    def test_candidates_one(self):
        self.check_candidates(1)

    # Technique: loop testing - candidates loop in assign_bug, 2 iterations
    def test_candidates_two(self):
        self.check_candidates(2)

    # Technique: loop testing - candidates loop in assign_bug, n - 1 = 4
    # iterations
    def test_candidates_n_minus_1(self):
        self.check_candidates(4)

    # Technique: loop testing - candidates loop in assign_bug, n = 5 iterations
    def test_candidates_n(self):
        self.check_candidates(5)

    # Technique: loop testing - candidates loop in assign_bug, n + 1 = 6
    # iterations
    def test_candidates_n_plus_1(self):
        self.check_candidates(6)


if __name__ == "__main__":
    unittest.main()
