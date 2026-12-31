import unittest

from ji239042056.test.link_bugs_base import LinkBugsBase

# Rule                    | R1     | R2     | R3        | R4      | R5
# ------------------------|--------|--------|-----------|---------|------
# Link type               | blocks | blocks | duplicate | related | other
# Either bug is Closed    | No     | Yes    | any       | any     | any
# ------------------------|--------|--------|-----------|---------|------
# Link is saved           | X      |        | X         | X       |
# Closed bugs error       |        | X      |           |         |
# Link type error         |        |        |           |         | X

NOT_CLOSED = ["Open", "In Progress", "Resolved", "Reopened"]
ALL_STATUSES = NOT_CLOSED + ["Closed"]


class TestLinkBugsDecisionTable(LinkBugsBase):
    """US16 - decision table tests, link type vs bug status."""

    def check_rule(self, link_type, pairs, error=None):
        # each pair is the status of the first bug and the other bug
        for status, other_status in pairs:
            with self.subTest(status=status, other_status=other_status):
                self.setUp()
                self.bugs["BUG-1"].status = status
                self.bugs["BUG-2"].status = other_status
                if error is not None:
                    self.assert_rejected(error, link_type=link_type)
                else:
                    self.link(link_type=link_type)
                    self.assertEqual(self.links("BUG-1"),
                                     [(link_type, "BUG-2")])

    def all_pairs(self):
        return [(first, second) for first in ALL_STATUSES
                for second in ALL_STATUSES]

    # Technique: decision table - R1, blocks and neither bug is closed
    def test_rule_1(self):
        self.check_rule("blocks", [pair for pair in self.all_pairs()
                                   if "Closed" not in pair])

    # Technique: decision table - R2, blocks and at least one bug is closed
    def test_rule_2(self):
        self.check_rule("blocks", [pair for pair in self.all_pairs()
                                   if "Closed" in pair],
                        "Closed bugs cannot be linked as blocks")

    # Technique: decision table - R3, duplicate with any status
    def test_rule_3(self):
        self.check_rule("duplicate", self.all_pairs())

    # Technique: decision table - R4, related with any status
    def test_rule_4(self):
        self.check_rule("related", self.all_pairs())

    # Technique: decision table - R5, unknown type with any status
    def test_rule_5(self):
        self.check_rule("unknown", self.all_pairs(), "Link type is not valid")


if __name__ == "__main__":
    unittest.main()
