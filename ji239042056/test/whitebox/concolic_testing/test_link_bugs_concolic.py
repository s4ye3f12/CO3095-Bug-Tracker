# US16 - Link bugs, link_bugs
# White-box technique: Concolic Testing

import unittest

from ji239042056.test.link_bugs_base import LinkBugsBase


# The short names, such as USER_OK, are explained in
# symbolic_execution/link_bugs_paths.txt
class TestLinkBugsConcolic(LinkBugsBase):

    # Run 1: starting input, a tester links BUG-1 as blocking BUG-2, path
    # constraint: USER_OK AND not (bug is None or other is None) AND bug_id !=
    # other_id AND link_type in LINK_TYPES AND link_type == "blocks" AND
    # check_blocks(bugs) works AND not ALREADY_LINKED AND link_type !=
    # "duplicate" AND link_type in REVERSE_LINKS
    def test_run_1(self):
        self.link("BUG-1", "BUG-2", "blocks")
        self.assertEqual(self.links("BUG-1"), [("blocks", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [("blocked_by", "BUG-1")])

    # Run 2: flips "not ALREADY_LINKED" from run 1, new path constraint:
    # USER_OK AND not (bug is None or other is None) AND bug_id != other_id AND
    # link_type in LINK_TYPES AND link_type == "blocks" AND check_blocks(bugs)
    # works AND ALREADY_LINKED
    def test_run_2(self):
        self.link("BUG-1", "BUG-2", "blocks")
        self.assert_rejected("already linked as blocks", "BUG-1", "BUG-2",
                             "blocks")

    # Run 3: flips "check_blocks(bugs) works" from run 1, new path constraint:
    # USER_OK AND not (bug is None or other is None) AND bug_id != other_id AND
    # link_type in LINK_TYPES AND link_type == "blocks" AND check_blocks(bugs)
    # raises
    def test_run_3(self):
        self.bugs["BUG-2"].status = "Closed"
        self.assert_rejected("Closed bugs cannot", "BUG-1", "BUG-2", "blocks")

    # Run 4: flips "link_type == "blocks"" from run 1, new path constraint:
    # USER_OK AND not (bug is None or other is None) AND bug_id != other_id AND
    # link_type in LINK_TYPES AND link_type != "blocks" AND ALREADY_LINKED
    def test_run_4(self):
        self.link("BUG-1", "BUG-2", "related")
        self.assert_rejected("already linked as related", "BUG-1", "BUG-2",
                             "related")

    # Run 5: flips "ALREADY_LINKED" from run 4, new path constraint: USER_OK
    # AND not (bug is None or other is None) AND bug_id != other_id AND
    # link_type in LINK_TYPES AND link_type != "blocks" AND not ALREADY_LINKED
    # AND link_type == "duplicate" AND check_duplicate(bugs) raises
    def test_run_5(self):
        self.link("BUG-2", "BUG-3", "duplicate")
        self.assert_rejected("is a duplicate itself", "BUG-1", "BUG-2",
                             "duplicate")

    # Run 6: flips "check_duplicate(bugs) raises" from run 5, new path
    # constraint: USER_OK AND not (bug is None or other is None) AND bug_id !=
    # other_id AND link_type in LINK_TYPES AND link_type != "blocks" AND not
    # ALREADY_LINKED AND link_type == "duplicate" AND check_duplicate(bugs)
    # works AND link_type not in REVERSE_LINKS
    def test_run_6(self):
        self.link("BUG-1", "BUG-2", "duplicate")
        self.assertEqual(self.links("BUG-1"), [("duplicate", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [])

    # Run 7: flips "link_type in LINK_TYPES" from run 1, new path constraint:
    # USER_OK AND not (bug is None or other is None) AND bug_id != other_id AND
    # link_type not in LINK_TYPES
    def test_run_7(self):
        self.assert_rejected("Link type is not valid", "BUG-1", "BUG-2",
                             "parent")

    # Run 8: flips "bug_id != other_id" from run 1, new path constraint:
    # USER_OK AND not (bug is None or other is None) AND bug_id == other_id
    def test_run_8(self):
        self.assert_rejected("linked to itself", "BUG-3", "BUG-3", "related")

    # Run 9: flips "not (bug is None or other is None)" from run 1, new path
    # constraint: USER_OK AND (bug is None or other is None)
    def test_run_9(self):
        self.assert_rejected("Bug not found", "BUG-9", "BUG-2", "related")

    # Run 10: flips "user.role in LINK_ROLES" from run 1, new path constraint:
    # user is not None AND user.active AND not user.locked AND user.role not in
    # LINK_ROLES
    def test_run_10(self):
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")

    # Run 11: flips "not user.locked" from run 1, new path constraint: user is
    # not None AND user.active AND user.locked
    def test_run_11(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Run 12: flips "user.active" from run 1, new path constraint: user is not
    # None AND not user.active
    def test_run_12(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Run 13: flips "user is not None" from run 1, new path constraint: user is
    # None
    def test_run_13(self):
        self.user = None
        self.assert_rejected("User not found")


if __name__ == "__main__":
    unittest.main()
