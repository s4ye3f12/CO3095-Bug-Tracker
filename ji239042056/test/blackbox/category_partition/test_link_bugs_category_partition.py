import unittest

from ji239042056.test.link_bugs_base import LinkBugsBase


# The frames are numbered in the same order as the choices in link_bugs.txt
class TestLinkBugsCategoryPartition(LinkBugsBase):
    """US16 - category partition tests for link_bugs."""

    # Technique: category partition - frame 1 <error>, User account = not found
    def test_frame_1(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: category partition - frame 2 <error>, User account =
    # deactivated
    def test_frame_2(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: category partition - frame 3 <error>, User account = locked
    def test_frame_3(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: category partition - frame 4 <error>, User role = cannot link
    # bugs
    def test_frame_4(self):
        self.user.role = "team member"
        self.assert_rejected("Your role cannot")

    # Technique: category partition - frame 5 <error>, Bug IDs = one is not
    # found
    def test_frame_5(self):
        self.assert_rejected("Bug not found", other_id="BUG-9")

    # Technique: category partition - frame 6 <error>, Bug IDs = both the same
    def test_frame_6(self):
        self.assert_rejected("linked to itself", other_id="BUG-1")

    # Technique: category partition - frame 7 <error>, Link type = not in the
    # list
    def test_frame_7(self):
        self.assert_rejected("Link type is not valid", link_type="copies")

    # Technique: category partition - frame 8 <error>, Existing link between
    # the bugs = same type
    def test_frame_8(self):
        self.link()
        self.assert_rejected("already linked as related")

    # Technique: category partition - frame 9 <single>, Existing link between
    # the bugs = different type
    def test_frame_9(self):
        self.link(link_type="blocks")
        self.link(link_type="related")
        self.assertEqual(self.links("BUG-1"),
                         [("blocks", "BUG-2"), ("related", "BUG-2")])

    # Technique: category partition - frame 10 <error>, Bug status = one is
    # closed but cannot be
    def test_frame_10(self):
        self.bugs["BUG-2"].status = "Closed"
        self.assert_rejected("Closed bugs cannot", link_type="blocks")

    # Technique: category partition - frame 11 <error>, Blocks links from the
    # other bug = straight back to this bug
    def test_frame_11(self):
        self.link("BUG-2", "BUG-1", "blocks")
        self.assert_rejected("circular dependency", link_type="blocks")

    # Technique: category partition - frame 12 <error>, Blocks links from the
    # other bug = back through another bug
    def test_frame_12(self):
        self.link("BUG-2", "BUG-3", "blocks")
        self.link("BUG-3", "BUG-1", "blocks")
        self.assert_rejected("circular dependency", link_type="blocks")

    # Technique: category partition - frame 13 <error>, Duplicate links = bug
    # is already a duplicate
    def test_frame_13(self):
        self.link("BUG-1", "BUG-3", "duplicate")
        self.assert_rejected("already a duplicate", link_type="duplicate")

    # Technique: category partition - frame 14 <error>, Duplicate links = other
    # bug is a duplicate
    def test_frame_14(self):
        self.link("BUG-2", "BUG-3", "duplicate")
        self.assert_rejected("is a duplicate itself", link_type="duplicate")

    # Technique: category partition - frame 15 <error>, Duplicate links = bug
    # is the original of another
    def test_frame_15(self):
        self.link("BUG-3", "BUG-1", "duplicate")
        self.assert_rejected("is the original of another",
                             link_type="duplicate")

    # Technique: category partition - frame 16, User account = working, User
    # role = can link bugs, Bug IDs = two different bugs, Link type =
    # duplicate, Existing link between the bugs = none, Bug status = one is
    # closed, Duplicate links = none that matter
    def test_frame_16(self):
        self.bugs["BUG-2"].status = "Closed"
        self.link(link_type="duplicate")
        self.assertEqual(self.links("BUG-1"), [("duplicate", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [])

    # Technique: category partition - frame 17, User account = working, User
    # role = can link bugs, Bug IDs = two different bugs, Link type =
    # duplicate, Existing link between the bugs = none, Bug status = both
    # unfinished, Duplicate links = none that matter
    def test_frame_17(self):
        self.link(link_type="duplicate")
        self.assertEqual(self.links("BUG-1"), [("duplicate", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [])

    # Technique: category partition - frame 18, User account = working, User
    # role = can link bugs, Bug IDs = two different bugs, Link type = blocks,
    # Existing link between the bugs = none, Bug status = both unfinished,
    # Blocks links from the other bug = do not reach this bug
    def test_frame_18(self):
        self.link(link_type="blocks")
        self.assertEqual(self.links("BUG-1"), [("blocks", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [("blocked_by", "BUG-1")])

    # Technique: category partition - frame 19, User account = working, User
    # role = can link bugs, Bug IDs = two different bugs, Link type = related,
    # Existing link between the bugs = none, Bug status = one is closed
    def test_frame_19(self):
        self.bugs["BUG-2"].status = "Closed"
        self.link(link_type="related")
        self.assertEqual(self.links("BUG-1"), [("related", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [("related", "BUG-1")])

    # Technique: category partition - frame 20, User account = working, User
    # role = can link bugs, Bug IDs = two different bugs, Link type = related,
    # Existing link between the bugs = none, Bug status = both unfinished
    def test_frame_20(self):
        self.link(link_type="related")
        self.assertEqual(self.links("BUG-1"), [("related", "BUG-2")])
        self.assertEqual(self.links("BUG-2"), [("related", "BUG-1")])


if __name__ == "__main__":
    unittest.main()
