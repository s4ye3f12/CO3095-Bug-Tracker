import unittest

from ji239042056.test.link_bugs_base import LinkBugsBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestLinkBugsMutation(LinkBugsBase):
    """US16 - mutation testing tests for link_bugs."""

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
        self.assertIs(self.link(), self.bugs["BUG-1"])

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the role
    # check
    def test_role_check(self):
        self.user.role = "team member"
        self.assert_rejected("Your role cannot")

    # Technique: mutation testing - COR, 'bug is None or other is None' changed
    # to 'and', and ROR, 'is' changed to 'is not'
    def test_bug_not_found(self):
        self.assert_rejected("Bug not found", "BUG-9", "BUG-2")
        self.assert_rejected("Bug not found", "BUG-1", "BUG-9")

    # Technique: mutation testing - ROR, 'bug_id == other_id' changed to '!='
    # and 'not in LINK_TYPES' changed to 'in'
    def test_value_checks(self):
        self.assert_rejected("linked to itself", "BUG-1", "BUG-1")
        self.assert_rejected("Link type is not valid", link_type="copies")

    # Technique: mutation testing - COR, 'or' changed to 'and' in the already
    # linked check, and ROR, 'in' changed to 'not in'
    def test_already_linked(self):
        self.link("BUG-1", "BUG-2", "duplicate")
        self.assert_rejected("already linked", "BUG-1", "BUG-2", "duplicate")
        self.assert_rejected("already linked", "BUG-2", "BUG-1", "duplicate")

    # Technique: mutation testing - COR, 'or' changed to 'and' in the Closed
    # check, and ROR, '==' changed to '!='
    def test_closed_bugs(self):
        self.bugs["BUG-1"].status = "Closed"
        self.assert_rejected("Closed bugs", "BUG-1", "BUG-2", "blocks")
        self.assert_rejected("Closed bugs", "BUG-2", "BUG-1", "blocks")
        self.link("BUG-1", "BUG-2", "related")
        self.assertEqual(self.links("BUG-1"), [("related", "BUG-2")])

    # Technique: mutation testing - ROR, 'link_type == "blocks"' or 'current ==
    # target_id' changed to '!='
    def test_circular_links(self):
        self.link("BUG-1", "BUG-2", "blocks")
        self.link("BUG-2", "BUG-3", "blocks")
        self.assert_rejected("circular", "BUG-3", "BUG-1", "blocks")
        self.link("BUG-3", "BUG-1", "related")
        self.assertIn(("related", "BUG-1"), self.links("BUG-3"))

    # Technique: mutation testing - ROR, 'link["type"] == link_type' changed to
    # '!=', so other links are followed
    def test_only_blocks_followed(self):
        self.link("BUG-2", "BUG-1", "related")
        self.link("BUG-1", "BUG-2", "blocks")
        self.assertIn(("blocks", "BUG-2"), self.links("BUG-1"))

    # Technique: mutation testing - COR, 'or' changed to 'and' when the chain
    # skips a bug, and ROR, 'in checked' or 'not in bugs' changed
    def test_chain_skips(self):
        # this is a loop that could only come from a damaged file
        self.bugs["BUG-2"].links = [{"type": "blocks", "bug_id": "BUG-3"},
                                    {"type": "blocks", "bug_id": "BUG-9"}]
        self.bugs["BUG-3"].links = [{"type": "blocks", "bug_id": "BUG-2"}]
        self.link("BUG-1", "BUG-2", "blocks")
        self.assertEqual(self.links("BUG-1"), [("blocks", "BUG-2")])

    # Technique: mutation testing - COR, a 'not' added to either duplicate
    # check, and ROR, 'link_type == "duplicate"' changed to '!='
    def test_duplicate_checks(self):
        self.link("BUG-1", "BUG-2", "duplicate")
        self.assert_rejected("already a duplicate", "BUG-1", "BUG-3",
                             "duplicate")
        self.assert_rejected("is a duplicate itself", "BUG-3", "BUG-1",
                             "duplicate")
        self.link("BUG-1", "BUG-3", "related")
        self.assertEqual(len(self.links("BUG-1")), 2)

    # Technique: mutation testing - ROR, 'bug.bug_id in ...' changed to 'not
    # in' in check_duplicate
    def test_original_check(self):
        self.link("BUG-1", "BUG-2", "duplicate")
        self.assert_rejected("is the original", "BUG-2", "BUG-3", "duplicate")
        self.link("BUG-3", "BUG-2", "duplicate")
        self.assertEqual(self.links("BUG-3"), [("duplicate", "BUG-2")])

    # Technique: mutation testing - ROR, 'link_type in REVERSE_LINKS' changed
    # to 'not in'
    def test_reverse_links(self):
        self.link("BUG-1", "BUG-2", "duplicate")
        self.link("BUG-1", "BUG-3", "blocks")
        self.assertEqual(self.links("BUG-2"), [])
        self.assertEqual(self.links("BUG-3"), [("blocked_by", "BUG-1")])


if __name__ == "__main__":
    unittest.main()
