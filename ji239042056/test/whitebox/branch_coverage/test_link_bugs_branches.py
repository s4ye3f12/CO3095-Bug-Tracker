import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.link_bugs_base import LinkBugsBase


class TestLinkBugsBranches(LinkBugsBase):
    """US16 - branch coverage tests for link_bugs and its helpers."""

    def add_link(self, bug_id, link_type, other_id):
        # adds a link directly, so the helpers can be tested on their own
        self.bugs[bug_id].links.append({"type": link_type,
                                        "bug_id": other_id})

    def reaches(self, start_id, target_id):
        return BugWorkflow.blocks_chain_reaches(self.bugs, start_id, target_id)

    # Technique: branch coverage - linked_ids loop runs 0 times, then the type
    # check is true and false
    def test_linked_ids(self):
        bug = self.bugs["BUG-1"]
        self.assertEqual(BugWorkflow.linked_ids(bug, "blocks"), [])
        self.add_link("BUG-1", "blocks", "BUG-2")
        self.add_link("BUG-1", "related", "BUG-3")
        self.assertEqual(BugWorkflow.linked_ids(bug, "blocks"), ["BUG-2"])

    # Technique: branch coverage - 'current == target_id' is true, first for
    # the start and then after following links
    def test_chain_reaches_target(self):
        self.assertTrue(self.reaches("BUG-1", "BUG-1"))
        self.add_link("BUG-1", "blocks", "BUG-2")
        self.add_link("BUG-2", "blocks", "BUG-3")
        self.assertTrue(self.reaches("BUG-1", "BUG-3"))

    # Technique: branch coverage - the while loop ends without the target
    def test_chain_ends(self):
        self.add_link("BUG-1", "blocks", "BUG-2")
        self.assertFalse(self.reaches("BUG-1", "BUG-4"))

    # Technique: branch coverage - 'current in checked' is true, the saved
    # links already have a cycle so this would never end without it
    def test_chain_skips_checked_bugs(self):
        self.add_link("BUG-1", "blocks", "BUG-2")
        self.add_link("BUG-2", "blocks", "BUG-1")
        self.assertFalse(self.reaches("BUG-1", "BUG-4"))

    # Technique: branch coverage - 'current not in bugs' is true
    def test_chain_skips_missing_bugs(self):
        self.add_link("BUG-1", "blocks", "BUG-99")
        self.assertFalse(self.reaches("BUG-1", "BUG-4"))

    # Technique: branch coverage - each part of the Closed check is true
    def test_closed_parts(self):
        for bug_id in ["BUG-1", "BUG-2"]:
            with self.subTest(bug_id=bug_id):
                self.setUp()
                self.bugs[bug_id].status = "Closed"
                self.assert_rejected("Closed bugs", link_type="blocks")

    # Technique: branch coverage - circular check is true in check_blocks
    def test_circular(self):
        self.add_link("BUG-2", "blocks", "BUG-1")
        self.assert_rejected("circular", link_type="blocks")

    # Technique: branch coverage - first check in check_duplicate is true
    def test_bug_already_a_duplicate(self):
        self.add_link("BUG-1", "duplicate", "BUG-3")
        self.assert_rejected("BUG-1 is already", link_type="duplicate")

    # Technique: branch coverage - second check in check_duplicate is true
    def test_original_is_a_duplicate(self):
        self.add_link("BUG-2", "duplicate", "BUG-3")
        self.assert_rejected("BUG-2 is a duplicate", link_type="duplicate")

    # Technique: branch coverage - check inside the check_duplicate loop is
    # true
    def test_bug_is_an_original(self):
        self.add_link("BUG-3", "duplicate", "BUG-1")
        self.assert_rejected("BUG-1 is the original", link_type="duplicate")

    # Technique: branch coverage - 'user is None' is true
    def test_user_is_none(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: branch coverage - 'not user.active' is true
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: branch coverage - 'user.locked' is true
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: branch coverage - LINK_ROLES check is true
    def test_role_not_allowed(self):
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")

    # Technique: branch coverage - each part of the missing bug check is true
    def test_bug_is_none(self):
        self.assert_rejected("Bug not found", bug_id="bad")
        self.assert_rejected("Bug not found", other_id="bad")

    # Technique: branch coverage - 'bug_id == other_id' is true
    def test_same_bug(self):
        self.assert_rejected("linked to itself", other_id="BUG-1")

    # Technique: branch coverage - LINK_TYPES check is true
    def test_type_not_valid(self):
        self.assert_rejected("Link type", link_type="bad")

    # Technique: branch coverage - each part of the already linked check is
    # true on its own
    def test_already_linked_parts(self):
        for bug_id, other_id in [("BUG-1", "BUG-2"), ("BUG-2", "BUG-1")]:
            with self.subTest(saved_on=bug_id):
                self.setUp()
                self.add_link(bug_id, "related", other_id)
                self.assert_rejected("already linked")

    # Technique: branch coverage - 'link_type == "blocks"' is true and the
    # reverse link is saved, every error check is false
    def test_blocks_is_saved(self):
        self.link(link_type="blocks")
        self.assertEqual(self.links("BUG-2"), [("blocked_by", "BUG-1")])

    # Technique: branch coverage - 'link_type == "duplicate"' is true and the
    # REVERSE_LINKS check is false
    def test_duplicate_is_saved(self):
        self.link(link_type="duplicate")
        self.assertEqual(self.links("BUG-1"), [("duplicate", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [])


if __name__ == "__main__":
    unittest.main()
