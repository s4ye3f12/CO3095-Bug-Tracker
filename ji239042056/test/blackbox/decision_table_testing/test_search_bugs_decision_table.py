import unittest

from ji239042056.test.search_bugs_base import SearchBugsBase

# All the filters are used together, "-" means it makes no difference

# Rule               | R1  | R2  | R3  | R4  | R5  | R6  | R7
# -------------------|-----|-----|-----|-----|-----|-----|-----
# User can see bug   | Yes | No  | Yes | Yes | Yes | Yes | Yes
# Status matches     | Yes | -   | No  | Yes | Yes | Yes | Yes
# Severity matches   | Yes | -   | -   | No  | Yes | Yes | Yes
# Assignee matches   | Yes | -   | -   | -   | No  | Yes | Yes
# Dates match        | Yes | -   | -   | -   | -   | No  | Yes
# Keyword matches    | Yes | -   | -   | -   | -   | -   | No
# -------------------|-----|-----|-----|-----|-----|-----|-----
# Bug is returned    | X   |     |     |     |     |     |
# Bug is left out    |     | X   | X   | X   | X   | X   | X

# US36 will save filters, so this also shows they work as a dictionary
FILTERS = {"status": "Open", "severity": ["high", "critical"],
           "assignee": "amy", "date_from": "2026-01-01",
           "date_to": "2026-01-31", "keyword": "login"}


class TestSearchBugsDecisionTable(SearchBugsBase):
    """US15 - decision table tests for search_bugs, combined filters."""

    def check_rule(self, returned, **changes):
        # this bug matches every filter until a rule changes something
        bug = self.add_bug(assignee="amy")
        for name, value in changes.items():
            setattr(bug, name, value)
        self.assert_found([bug] if returned else [], **FILTERS)

    # Technique: decision table - R1, every filter matches
    def test_rule_1(self):
        self.check_rule(True)

    # Technique: decision table - R2, the bug is private
    def test_rule_2(self):
        self.check_rule(False, private=True)

    # Technique: decision table - R3, status does not match
    def test_rule_3(self):
        self.check_rule(False, status="Closed")

    # Technique: decision table - R4, severity does not match
    def test_rule_4(self):
        self.check_rule(False, severity="low")

    # Technique: decision table - R5, assignee does not match
    def test_rule_5(self):
        self.check_rule(False, assignee="ben")

    # Technique: decision table - R6, dates do not match
    def test_rule_6(self):
        self.check_rule(False, created_at="2026-02-01T00:00:00")

    # Technique: decision table - R7, keyword does not match
    def test_rule_7(self):
        self.check_rule(False, title="Search is slow")


if __name__ == "__main__":
    unittest.main()
