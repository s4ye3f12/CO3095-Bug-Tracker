import json
import unittest

from ji239042056.test.link_bugs_base import LinkBugsBase


class TestLinkBugsPartitions(LinkBugsBase):
    """US16 - equivalence partitioning tests for link_bugs."""

    # Technique: equivalence partitioning - valid type, blocks
    def test_blocks(self):
        self.assertIs(self.link(link_type="blocks"), self.bugs["BUG-1"])
        self.assertEqual(self.links("BUG-1"), [("blocks", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [("blocked_by", "BUG-1")])

    # Technique: equivalence partitioning - valid type, duplicate
    def test_duplicate(self):
        self.assertIs(self.link(link_type="duplicate"), self.bugs["BUG-1"])
        self.assertEqual(self.links("BUG-1"), [("duplicate", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [])

    # Technique: equivalence partitioning - valid type, related
    def test_related(self):
        self.assertIs(self.link(link_type="related"), self.bugs["BUG-1"])
        self.assertEqual(self.links("BUG-1"), [("related", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [("related", "BUG-1")])

    # Technique: equivalence partitioning - invalid link types
    def test_invalid_types(self):
        for link_type in ["blocked_by", "Blocks", "", None]:
            with self.subTest(link_type=link_type):
                self.assert_rejected("Link type is not valid",
                                     link_type=link_type)

    # Technique: equivalence partitioning - every role that can link bugs
    def test_allowed_roles(self):
        for role in ["tester", "developer", "project manager", "admin"]:
            with self.subTest(role=role):
                self.setUp()
                self.user.role = role
                self.link()
                self.assertEqual(self.links("BUG-1"), [("related", "BUG-2")])

    # Technique: equivalence partitioning - roles that cannot link bugs
    def test_roles_not_allowed(self):
        for role in ["team member", "guest"]:
            with self.subTest(role=role):
                self.user.role = role
                self.assert_rejected("Your role cannot link bugs")

    # Technique: equivalence partitioning - invalid account, deactivated
    def test_deactivated_user(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: equivalence partitioning - invalid account, locked
    def test_locked_user(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: equivalence partitioning - invalid account, no user
    def test_missing_user(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: equivalence partitioning - bugs that do not exist
    def test_missing_bugs(self):
        self.assert_rejected("Bug not found", bug_id="BUG-99")
        self.assert_rejected("Bug not found", other_id="BUG-99")

    # Technique: equivalence partitioning - link already exists, same way round
    def test_same_link_again(self):
        for link_type in ["duplicate", "blocks", "related"]:
            with self.subTest(link_type=link_type):
                self.setUp()
                self.link(link_type=link_type)
                self.assert_rejected("already linked as " + link_type,
                                     link_type=link_type)

    # Technique: equivalence partitioning - link already exists, reversed
    def test_reversed_link(self):
        for link_type in ["duplicate", "related"]:
            with self.subTest(link_type=link_type):
                self.setUp()
                self.link(link_type=link_type)
                self.assert_rejected("already linked as " + link_type,
                                     "BUG-2", "BUG-1", link_type)

    # Technique: equivalence partitioning - same bugs with a different type
    def test_different_type_for_the_same_bugs(self):
        self.link(link_type="related")
        self.link(link_type="blocks")
        self.assertEqual(self.links("BUG-1"),
                         [("related", "BUG-2"), ("blocks", "BUG-2")])

    # Technique: equivalence partitioning - valid, two duplicates of one bug
    def test_two_duplicates_of_one_original(self):
        self.link("BUG-1", "BUG-3", "duplicate")
        self.link("BUG-2", "BUG-3", "duplicate")
        self.assertEqual(self.links("BUG-2"), [("duplicate", "BUG-3")])

    # Technique: equivalence partitioning - history is added to both bugs
    def test_history(self):
        cases = [("duplicate", "Marked as a duplicate of BUG-2",
                  "Marked as the original of BUG-1"),
                 ("blocks", "Linked as blocking BUG-2",
                  "Linked as blocked by BUG-1"),
                 ("related", "Linked as related to BUG-2",
                  "Linked as related to BUG-1")]
        for link_type, action, other_action in cases:
            with self.subTest(link_type=link_type):
                self.setUp()
                self.link(link_type=link_type)
                for bug_id, expected in [("BUG-1", action),
                                         ("BUG-2", other_action)]:
                    history = self.bugs[bug_id].history
                    self.assertEqual(len(history), 1)
                    self.assertEqual(history[0]["action"], expected)
                    self.assertEqual(history[0]["user"], "jen")
                    self.assertIn("time", history[0])

    # Technique: equivalence partitioning - links can be saved to JSON, and
    # circular links are still found after loading
    def test_links_after_json(self):
        self.link(link_type="blocks")
        for bug in self.bugs.values():
            loaded = json.loads(json.dumps(bug.links))
            self.assertEqual(loaded, bug.links)
            bug.links = loaded
        self.assert_rejected("circular", "BUG-2", "BUG-1", "blocks")


if __name__ == "__main__":
    unittest.main()
