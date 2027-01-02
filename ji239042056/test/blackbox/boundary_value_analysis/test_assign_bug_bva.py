import unittest

from source.bug_workflow import MAX_WORKLOAD
from ji239042056.test.assign_bug_base import AssignBugBase


# I made these to test around the workload limit, since that is where a
# mistake like using > instead of >= would show up
class TestAssignBugBoundaries(AssignBugBase):
    """US13 - boundary value analysis tests for assign_bug."""

    def setUp(self):
        # one developer, so the workload limit decides the result
        super().setUp()
        del self.users["ben"]

    # Technique: boundary value analysis - workload 0, the minimum
    def test_workload_zero(self):
        self.assert_assigned("amy")

    # Technique: boundary value analysis - workload 1, just above the minimum
    def test_workload_one(self):
        self.give_work("amy", 1)
        self.assert_assigned("amy")

    # Technique: boundary value analysis - workload one below the limit
    def test_workload_below_limit(self):
        self.give_work("amy", MAX_WORKLOAD - 1)
        self.assert_assigned("amy")

    # Technique: boundary value analysis - workload exactly at the limit
    def test_workload_at_limit(self):
        self.give_work("amy", MAX_WORKLOAD)
        self.assert_rejected("maximum workload")

    # Technique: boundary value analysis - workload one above the limit
    def test_workload_above_limit(self):
        self.give_work("amy", MAX_WORKLOAD + 1)
        self.assert_rejected("maximum workload")

    # Technique: boundary value analysis - limit reached only by counting the
    # bug that is being assigned, so the real workload is one below it
    def test_limit_does_not_include_this_bug(self):
        self.bug.assignee = "amy"
        self.give_work("amy", MAX_WORKLOAD - 1)
        self.assert_assigned("amy")

    # Technique: boundary value analysis - workloads that differ by one
    def test_workloads_one_apart(self):
        self.add_user("ben")
        self.give_work("amy", MAX_WORKLOAD)
        self.give_work("ben", MAX_WORKLOAD - 1)
        self.assert_assigned("ben")

    # Technique: boundary value analysis - 0 developers, below the minimum
    def test_zero_developers(self):
        del self.users["amy"]
        self.assert_rejected("No developer is available")

    # Technique: boundary value analysis - low, mid-range and high workloads
    # inside the limits 0 to 4
    def test_workload_low_mid_range_and_high(self):
        for workload in [1, 2, 3]:
            with self.subTest(workload=workload):
                self.setUp()
                self.give_work("amy", workload)
                self.assert_assigned("amy")


if __name__ == "__main__":
    unittest.main()
