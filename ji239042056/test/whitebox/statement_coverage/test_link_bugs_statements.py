import unittest

from ji239042056.test.link_bugs_base import LinkBugsBase


class TestLinkBugsStatements(LinkBugsBase):
    """US16 - statement coverage tests for link_bugs."""

    # Technique: statement coverage - runs the "User not found" line
    def test_user_not_found(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: statement coverage - runs the "account has been deactivated"
    # line
    def test_user_deactivated(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: statement coverage - runs the "account is locked" line
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: statement coverage - runs the "Your role cannot" line
    def test_role_not_allowed(self):
        self.user.role = "team member"
        self.assert_rejected("Your role cannot")

    # Technique: statement coverage - runs the error line for each bug ID and
    # link type that is not valid
    def test_value_errors(self):
        self.assert_rejected("Bug not found", "BUG-9")
        self.assert_rejected("linked to itself", "BUG-1", "BUG-1")
        self.assert_rejected("Link type is not valid", link_type="copies")

    # Technique: statement coverage - runs the "already linked" line
    def test_already_linked(self):
        self.link()
        self.assert_rejected("already linked as related")

    # Technique: statement coverage - runs the "Closed bugs" line in
    # check_blocks
    def test_closed_bug(self):
        self.bugs["BUG-1"].status = "Closed"
        self.assert_rejected("Closed bugs cannot", link_type="blocks")

    # Technique: statement coverage - runs the "circular" line and 'return
    # True' in blocks_chain_reaches
    def test_circular_link(self):
        self.link("BUG-2", "BUG-1", "blocks")
        self.assert_rejected("circular dependency", link_type="blocks")

    # Technique: statement coverage - runs 'continue' and 'return False' in
    # blocks_chain_reaches
    def test_chain_has_missing_bug(self):
        self.link("BUG-2", "BUG-3", "blocks")
        del self.bugs["BUG-3"]
        self.link(link_type="blocks")
        self.assertEqual(self.links("BUG-1"), [("blocks", "BUG-2")])

    # Technique: statement coverage - runs each error line in check_duplicate
    def test_duplicate_errors(self):
        self.link("BUG-2", "BUG-3", "duplicate")
        self.assert_rejected("already a duplicate", "BUG-2", "BUG-1",
                             "duplicate")
        self.assert_rejected("is a duplicate itself", "BUG-1", "BUG-2",
                             "duplicate")
        self.assert_rejected("is the original", "BUG-3", "BUG-1",
                             "duplicate")

    # Technique: statement coverage - runs the lines that save both links and
    # both history entries
    def test_link_saved(self):
        self.link()
        self.assertEqual(self.links("BUG-1"), [("related", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [("related", "BUG-1")])
        self.assertEqual(self.bugs["BUG-1"].history[0]["action"],
                         "Linked as related to BUG-2")
        self.assertEqual(self.bugs["BUG-2"].history[0]["action"],
                         "Linked as related to BUG-1")


if __name__ == "__main__":
    unittest.main()
