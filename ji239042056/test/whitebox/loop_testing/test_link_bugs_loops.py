import unittest

from source.bug_workflow import BugWorkflow
from source.models import Bug
from ji239042056.test.link_bugs_base import LinkBugsBase


# There is no maximum for these loops, so n = 5 is used. The 'while' loop in
# blocks_chain_reaches always has one bug to check, so it cannot be skipped.
class TestLinkBugsLoops(LinkBugsBase):
    """US16 - loop testing tests for link_bugs."""

    def add_bugs(self, amount):
        for number in range(5, amount + 1):
            bug_id = "BUG-" + str(number)
            self.bugs[bug_id] = Bug(bug_id, "Title", "No effect", "Website",
                                    "tom", "high", "low")

    def check_links(self, count):
        self.add_bugs(10)
        ids = ["BUG-" + str(number) for number in range(2, count + 2)]
        for bug_id in ids:
            self.link("BUG-1", bug_id, "blocks")
        self.assertEqual(BugWorkflow.linked_ids(self.bugs["BUG-1"], "blocks"),
                         ids)

    def check_chain(self, count):
        # BUG-2 blocks BUG-3, BUG-3 blocks BUG-4 and so on
        self.add_bugs(10)
        for number in range(2, count + 1):
            self.link("BUG-" + str(number), "BUG-" + str(number + 1),
                      "blocks")
        self.link("BUG-1", "BUG-2", "blocks")
        self.assertEqual(self.links("BUG-1"), [("blocks", "BUG-2")])
        # the last bug in the chain cannot block the first one
        self.assert_rejected("circular dependency", "BUG-" + str(count + 1),
                             "BUG-1", "blocks")

    def check_existing(self, count):
        # only the last bug is a duplicate of BUG-1
        bug = self.bugs["BUG-1"]
        other = self.bugs["BUG-2"]
        bugs = {}
        for number in range(count):
            bugs[number] = Bug(number, "Title", "No effect", "Website", "tom",
                               "high", "low")
        BugWorkflow.check_duplicate(bugs, bug, other)
        if count:
            bugs[count - 1].links.append({"type": "duplicate",
                                          "bug_id": "BUG-1"})
            with self.assertRaisesRegex(ValueError, "is the original"):
                BugWorkflow.check_duplicate(bugs, bug, other)

    # Technique: loop testing - links loop in linked_ids, skipped
    def test_links_skip(self):
        self.check_links(0)

    # Technique: loop testing - links loop in linked_ids, 1 iteration
    def test_links_one(self):
        self.check_links(1)

    # Technique: loop testing - links loop in linked_ids, 2 iterations
    def test_links_two(self):
        self.check_links(2)

    # Technique: loop testing - links loop in linked_ids, n - 1 = 4 iterations
    def test_links_n_minus_1(self):
        self.check_links(4)

    # Technique: loop testing - links loop in linked_ids, n = 5 iterations
    def test_links_n(self):
        self.check_links(5)

    # Technique: loop testing - links loop in linked_ids, n + 1 = 6 iterations
    def test_links_n_plus_1(self):
        self.check_links(6)

    # Technique: loop testing - 'while' loop in blocks_chain_reaches, 1
    # iteration
    def test_chain_one(self):
        self.check_chain(1)

    # Technique: loop testing - 'while' loop in blocks_chain_reaches, 2
    # iterations
    def test_chain_two(self):
        self.check_chain(2)

    # Technique: loop testing - 'while' loop in blocks_chain_reaches, n - 1 = 4
    # iterations
    def test_chain_n_minus_1(self):
        self.check_chain(4)

    # Technique: loop testing - 'while' loop in blocks_chain_reaches, n = 5
    # iterations
    def test_chain_n(self):
        self.check_chain(5)

    # Technique: loop testing - 'while' loop in blocks_chain_reaches, n + 1 = 6
    # iterations
    def test_chain_n_plus_1(self):
        self.check_chain(6)

    # Technique: loop testing - bugs loop in check_duplicate, skipped
    def test_existing_skip(self):
        self.check_existing(0)

    # Technique: loop testing - bugs loop in check_duplicate, 1 iteration
    def test_existing_one(self):
        self.check_existing(1)

    # Technique: loop testing - bugs loop in check_duplicate, 2 iterations
    def test_existing_two(self):
        self.check_existing(2)

    # Technique: loop testing - bugs loop in check_duplicate, n - 1 = 4
    # iterations
    def test_existing_n_minus_1(self):
        self.check_existing(4)

    # Technique: loop testing - bugs loop in check_duplicate, n = 5 iterations
    def test_existing_n(self):
        self.check_existing(5)

    # Technique: loop testing - bugs loop in check_duplicate, n + 1 = 6
    # iterations
    def test_existing_n_plus_1(self):
        self.check_existing(6)


if __name__ == "__main__":
    unittest.main()
