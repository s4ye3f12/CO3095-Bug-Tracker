import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.link_bugs_base import LinkBugsBase


class TestLinkBugsConditions(LinkBugsBase):
    """US16 - condition testing tests for link_bugs."""

    # Technique: condition testing - 'user is None' is true, then false
    def test_user_is_none(self):
        user = self.user
        self.user = None
        self.assert_rejected("User not found")
        self.user = user
        self.assertIs(self.link(), self.bugs["BUG-1"])

    # Technique: condition testing - 'not user.active' is true, then false
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")
        self.user.active = True
        self.assertIs(self.link(), self.bugs["BUG-1"])

    # Technique: condition testing - 'user.locked' is true, then false
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")
        self.user.locked = False
        self.assertIs(self.link(), self.bugs["BUG-1"])

    # Technique: condition testing - 'user.role not in LINK_ROLES' is true,
    # then false
    def test_role_not_allowed(self):
        role = self.user.role
        self.user.role = "team member"
        self.assert_rejected("Your role cannot")
        self.user.role = role
        self.assertIs(self.link(), self.bugs["BUG-1"])

    # Technique: condition testing - 'bug is None' is true, then 'other is
    # None' is true, then both are false
    def test_bug_is_none(self):
        self.assert_rejected("Bug not found", "BUG-9", "BUG-2")
        self.assert_rejected("Bug not found", "BUG-1", "BUG-9")
        self.link()
        self.assertEqual(self.links("BUG-1"), [("related", "BUG-2")])

    # Technique: condition testing - 'bug_id == other_id' is true, then false
    def test_same_bug(self):
        self.assert_rejected("linked to itself", "BUG-1", "BUG-1")
        self.link()
        self.assertEqual(self.links("BUG-1"), [("related", "BUG-2")])

    # Technique: condition testing - 'link_type not in LINK_TYPES' is true,
    # then false for each type
    def test_link_types(self):
        self.assert_rejected("Link type is not valid", link_type="copies")
        self.link("BUG-1", "BUG-2", "duplicate")
        self.link("BUG-1", "BUG-3", "blocks")
        self.link("BUG-1", "BUG-4", "related")
        self.assertEqual(self.links("BUG-1"),
                         [("duplicate", "BUG-2"), ("blocks", "BUG-3"),
                          ("related", "BUG-4")])

    # Technique: condition testing - the first 'already linked' check is true,
    # then only the second is true, then both are false
    def test_already_linked(self):
        self.link("BUG-1", "BUG-2", "duplicate")
        self.assert_rejected("already linked", "BUG-1", "BUG-2", "duplicate")
        self.assert_rejected("already linked", "BUG-2", "BUG-1", "duplicate")
        self.link("BUG-1", "BUG-2", "related")
        self.assertEqual(len(self.links("BUG-1")), 2)

    # Technique: condition testing - check_blocks: each Closed check is true in
    # turn, then both are false
    def test_closed_bugs(self):
        for bug_id in ["BUG-1", "BUG-2"]:
            with self.subTest(bug_id=bug_id):
                self.bugs[bug_id].status = "Closed"
                self.assert_rejected("Closed bugs cannot", link_type="blocks")
                self.bugs[bug_id].status = "Open"
        self.link(link_type="blocks")
        self.assertEqual(self.links("BUG-1"), [("blocks", "BUG-2")])

    # Technique: condition testing - check_blocks: the circular link check is
    # true, then false
    def test_circular_link(self):
        self.link("BUG-1", "BUG-2", "blocks")
        self.assert_rejected("circular dependency", "BUG-2", "BUG-1",
                             "blocks")
        self.link("BUG-2", "BUG-3", "blocks")
        self.assertEqual(self.links("BUG-3"), [("blocked_by", "BUG-2")])

    # Technique: condition testing - blocks_chain_reaches: 'current ==
    # target_id' is true, then false
    def test_chain_reaches(self):
        self.link("BUG-1", "BUG-2", "blocks")
        self.assertTrue(BugWorkflow.blocks_chain_reaches(
            self.bugs, "BUG-1", "BUG-2"))
        self.assertFalse(BugWorkflow.blocks_chain_reaches(
            self.bugs, "BUG-1", "BUG-3"))

    # Technique: condition testing - blocks_chain_reaches: 'current in checked'
    # is true, then 'current not in bugs' is true
    def test_chain_skips(self):
        self.link("BUG-1", "BUG-2", "blocks")
        self.link("BUG-1", "BUG-3", "blocks")
        self.link("BUG-2", "BUG-4", "blocks")
        self.link("BUG-3", "BUG-4", "blocks")
        self.assertFalse(BugWorkflow.blocks_chain_reaches(
            self.bugs, "BUG-1", "BUG-9"))
        del self.bugs["BUG-4"]
        self.assertFalse(BugWorkflow.blocks_chain_reaches(
            self.bugs, "BUG-1", "BUG-9"))

    # Technique: condition testing - each condition in check_duplicate is true,
    # then all are false
    def test_check_duplicate(self):
        self.link("BUG-2", "BUG-3", "duplicate")
        self.assert_rejected("already a duplicate", "BUG-2", "BUG-1",
                             "duplicate")
        self.assert_rejected("is a duplicate itself", "BUG-1", "BUG-2",
                             "duplicate")
        self.assert_rejected("is the original", "BUG-3", "BUG-1",
                             "duplicate")
        self.link("BUG-1", "BUG-3", "duplicate")
        self.assertEqual(self.links("BUG-1"), [("duplicate", "BUG-3")])

    # Technique: condition testing - 'link_type in REVERSE_LINKS' is true, then
    # false
    def test_reverse_link(self):
        self.link("BUG-1", "BUG-2", "blocks")
        self.link("BUG-1", "BUG-3", "duplicate")
        self.assertEqual(self.links("BUG-2"), [("blocked_by", "BUG-1")])
        self.assertEqual(self.links("BUG-3"), [])


if __name__ == "__main__":
    unittest.main()
