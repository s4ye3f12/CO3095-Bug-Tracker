# US16 - Link bugs, link_bugs
# White-box technique: Symbolic Execution

import unittest

from ji239042056.test.link_bugs_base import LinkBugsBase


# The path tree and the meaning of the short names, such as USER_OK, are in
# link_bugs_paths.txt
class TestLinkBugsSymbolic(LinkBugsBase):

    # Path 1: user is None
    def test_path_1(self):
        self.user = None
        self.assert_rejected("User not found")

    # Path 2: user is not None AND not user.active
    def test_path_2(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Path 3: user is not None AND user.active AND user.locked
    def test_path_3(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Path 4: user is not None AND user.active AND not user.locked AND
    # user.role not in LINK_ROLES
    def test_path_4(self):
        self.user.role = "team member"
        self.assert_rejected("Your role cannot")

    # Path 5: USER_OK AND (bug is None or other is None)
    def test_path_5(self):
        self.assert_rejected("Bug not found", "BUG-1", "BUG-9", "related")

    # Path 6: USER_OK AND not (bug is None or other is None) AND bug_id ==
    # other_id
    def test_path_6(self):
        self.assert_rejected("linked to itself", "BUG-1", "BUG-1", "related")

    # Path 7: USER_OK AND not (bug is None or other is None) AND bug_id !=
    # other_id AND link_type not in LINK_TYPES
    def test_path_7(self):
        self.assert_rejected("Link type is not valid", "BUG-1", "BUG-2",
                             "copies")

    # Path 8: USER_OK AND not (bug is None or other is None) AND bug_id !=
    # other_id AND link_type in LINK_TYPES AND link_type == "blocks" AND
    # check_blocks(bugs) raises
    def test_path_8(self):
        self.link("BUG-2", "BUG-1", "blocks")
        self.assert_rejected("circular dependency", "BUG-1", "BUG-2", "blocks")

    # Path 9: USER_OK AND not (bug is None or other is None) AND bug_id !=
    # other_id AND link_type in LINK_TYPES AND link_type == "blocks" AND
    # check_blocks(bugs) works AND ALREADY_LINKED
    def test_path_9(self):
        self.link("BUG-1", "BUG-2", "blocks")
        self.assert_rejected("already linked as blocks", "BUG-1", "BUG-2",
                             "blocks")

    # Path 10: USER_OK AND not (bug is None or other is None) AND bug_id !=
    # other_id AND link_type in LINK_TYPES AND link_type == "blocks" AND
    # check_blocks(bugs) works AND not ALREADY_LINKED AND link_type !=
    # "duplicate" AND link_type in REVERSE_LINKS
    def test_path_10(self):
        self.link("BUG-1", "BUG-2", "blocks")
        self.assertEqual(self.links("BUG-1"), [("blocks", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [("blocked_by", "BUG-1")])

    # Path 11: USER_OK AND not (bug is None or other is None) AND bug_id !=
    # other_id AND link_type in LINK_TYPES AND link_type != "blocks" AND
    # ALREADY_LINKED
    def test_path_11(self):
        self.link("BUG-1", "BUG-2", "related")
        self.assert_rejected("already linked as related", "BUG-1", "BUG-2",
                             "related")

    # Path 12: USER_OK AND not (bug is None or other is None) AND bug_id !=
    # other_id AND link_type in LINK_TYPES AND link_type != "blocks" AND not
    # ALREADY_LINKED AND link_type == "duplicate" AND check_duplicate(bugs)
    # raises
    def test_path_12(self):
        self.link("BUG-1", "BUG-3", "duplicate")
        self.assert_rejected("already a duplicate", "BUG-1", "BUG-2",
                             "duplicate")

    # Path 13: USER_OK AND not (bug is None or other is None) AND bug_id !=
    # other_id AND link_type in LINK_TYPES AND link_type != "blocks" AND not
    # ALREADY_LINKED AND link_type == "duplicate" AND check_duplicate(bugs)
    # works AND link_type not in REVERSE_LINKS
    def test_path_13(self):
        self.link("BUG-1", "BUG-2", "duplicate")
        self.assertEqual(self.links("BUG-1"), [("duplicate", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [])

    # Path 14: USER_OK AND not (bug is None or other is None) AND bug_id !=
    # other_id AND link_type in LINK_TYPES AND link_type != "blocks" AND not
    # ALREADY_LINKED AND link_type != "duplicate" AND link_type in
    # REVERSE_LINKS
    def test_path_14(self):
        self.link("BUG-1", "BUG-2", "related")
        self.assertEqual(self.links("BUG-1"), [("related", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [("related", "BUG-1")])


if __name__ == "__main__":
    unittest.main()
