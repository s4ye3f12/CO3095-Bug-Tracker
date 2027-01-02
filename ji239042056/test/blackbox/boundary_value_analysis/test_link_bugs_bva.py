import unittest

from ji239042056.test.link_bugs_base import LinkBugsBase
from source.models import Bug


class TestLinkBugsBoundaries(LinkBugsBase):
    """US16 - boundary value analysis tests for link_bugs."""

    # Technique: boundary value analysis - cycle of length 1, a self-link
    def test_self_link(self):
        for link_type in ["duplicate", "blocks", "related"]:
            with self.subTest(link_type=link_type):
                self.assert_rejected("cannot be linked to itself", "BUG-1",
                                     "BUG-1", link_type)

    # Technique: boundary value analysis - cycle of length 2
    def test_cycle_of_two(self):
        self.link("BUG-1", "BUG-2", "blocks")
        self.assert_rejected("circular", "BUG-2", "BUG-1", "blocks")

    # Technique: boundary value analysis - cycle of length 3
    def test_cycle_of_three(self):
        self.link("BUG-1", "BUG-2", "blocks")
        self.link("BUG-2", "BUG-3", "blocks")
        self.assert_rejected("circular", "BUG-3", "BUG-1", "blocks")

    # Technique: boundary value analysis - just valid, the last link goes
    # forwards so there is no cycle
    def test_three_bugs_without_a_cycle(self):
        self.link("BUG-1", "BUG-2", "blocks")
        self.link("BUG-2", "BUG-3", "blocks")
        self.link("BUG-1", "BUG-3", "blocks")
        self.assertEqual(self.links("BUG-3"),
                         [("blocked_by", "BUG-2"), ("blocked_by", "BUG-1")])

    # Technique: boundary value analysis - duplicate chain of 1 is the longest
    # allowed, 2 is rejected from either end
    def test_duplicate_chain_length(self):
        self.link("BUG-2", "BUG-3", "duplicate")
        self.assert_rejected("BUG-2 is a duplicate itself", "BUG-1", "BUG-2",
                             "duplicate")
        self.assert_rejected("BUG-3 is the original", "BUG-3", "BUG-4",
                             "duplicate")

    # Technique: boundary value analysis - a bug can have 1 original, not 2
    def test_second_original(self):
        self.link("BUG-1", "BUG-2", "duplicate")
        self.assert_rejected("BUG-1 is already a duplicate", "BUG-1", "BUG-3",
                             "duplicate")

    # Technique: boundary value analysis - no bugs, then only one bug
    def test_smallest_numbers_of_bugs(self):
        only_bug = self.bugs["BUG-1"]
        for bugs in [{}, {"BUG-1": only_bug}]:
            with self.subTest(count=len(bugs)):
                self.bugs = bugs
                self.assert_rejected("Bug not found")

    # Technique: boundary value analysis - low, mid-range and high cycle
    # lengths, there is no maximum so 20 is used as a high value
    def test_cycle_low_mid_range_and_high(self):
        for length in [4, 10, 20]:
            with self.subTest(length=length):
                self.setUp()
                for number in range(1, length + 1):
                    bug_id = "BUG-" + str(number)
                    if bug_id not in self.bugs:
                        self.bugs[bug_id] = Bug(bug_id, "Bug " + bug_id,
                                                "No effect", "Website",
                                                "jen", "high", "low")
                for number in range(1, length):
                    self.link("BUG-" + str(number), "BUG-" + str(number + 1),
                              "blocks")
                self.assert_rejected("circular", "BUG-" + str(length),
                                     "BUG-1", "blocks")


if __name__ == "__main__":
    unittest.main()
