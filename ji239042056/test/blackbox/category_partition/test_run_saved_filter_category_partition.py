import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase


# The frames are numbered in the same order as the choices in
# run_saved_filter.txt
class TestRunFilterCategoryPartition(SavedFiltersBase):
    """US36 - category partition tests for run_saved_filter."""

    # Technique: category partition - frame 1 <error>, User account = not found
    def test_frame_1(self):
        self.user = None
        self.assert_run_error("User not found")

    # Technique: category partition - frame 2 <error>, User account =
    # deactivated
    def test_frame_2(self):
        self.user.active = False
        self.assert_run_error("deactivated")

    # Technique: category partition - frame 3 <error>, User account = locked
    def test_frame_3(self):
        self.user.locked = True
        self.assert_run_error("locked")

    # Technique: category partition - frame 4 <error>, User role = not a real
    # role
    def test_frame_4(self):
        self.user.role = "guest"
        self.assert_run_error("Your role cannot")

    # Technique: category partition - frame 5 <error>, Filter name = blank
    def test_frame_5(self):
        self.assert_run_error("Filter name is required", " ")

    # Technique: category partition - frame 6 <error>, Filter name = not saved
    def test_frame_6(self):
        self.save("Mine")
        self.assert_run_error("Saved filter not found: Other", "Other")

    # Technique: category partition - frame 7 <error>, Bugs = not a dictionary
    def test_frame_7(self):
        self.save()
        self.bugs = []
        self.assert_run_error("Bugs must be a dictionary")

    # Technique: category partition - frame 8 <single>, Bugs = none
    def test_frame_8(self):
        self.save()
        self.assertEqual(self.run_filter(), [])

    # Technique: category partition - frame 9 <single>, Bugs = match but
    # private
    def test_frame_9(self):
        self.save()
        self.add_bug(private=True)
        self.assertEqual(self.run_filter(), [])

    # Technique: category partition - frame 10 <error>, Saved filters = none
    def test_frame_10(self):
        self.assert_run_error("You have no saved filters")

    # Technique: category partition - frame 11 <error>, Saved filters = only
    # saved by another user
    def test_frame_11(self):
        self.saved = {"tom": {"My filter": {"status": "Open"}}}
        self.assert_run_error("You have no saved filters")

    # Technique: category partition - frame 12 <error>, Saved filters = damaged
    # since it was saved
    def test_frame_12(self):
        self.saved = {"jen": {"My filter": {"status": "Done"}}}
        self.assert_run_error("Saved filter My filter is not valid")

    # Technique: category partition - frame 13, User account = working, User
    # role = real role, Filter name = same capitals, Bugs = some match, Saved
    # filters = valid
    def test_frame_13(self):
        self.save("Mine")
        bug = self.add_bug()
        self.add_bug(status="Closed")
        self.assertEqual(self.run_filter("Mine"), [bug])

    # Technique: category partition - frame 14, User account = working, User
    # role = real role, Filter name = same capitals, Bugs = none match, Saved
    # filters = valid
    def test_frame_14(self):
        self.save("Mine")
        self.add_bug(status="Closed")
        self.assertEqual(self.run_filter("Mine"), [])

    # Technique: category partition - frame 15, User account = working, User
    # role = real role, Filter name = different capitals, Bugs = some match,
    # Saved filters = valid
    def test_frame_15(self):
        self.save("Mine")
        bug = self.add_bug()
        self.add_bug(status="Closed")
        self.assertEqual(self.run_filter("mine"), [bug])

    # Technique: category partition - frame 16, User account = working, User
    # role = real role, Filter name = different capitals, Bugs = none match,
    # Saved filters = valid
    def test_frame_16(self):
        self.save("Mine")
        self.add_bug(status="Closed")
        self.assertEqual(self.run_filter("mine"), [])


if __name__ == "__main__":
    unittest.main()
