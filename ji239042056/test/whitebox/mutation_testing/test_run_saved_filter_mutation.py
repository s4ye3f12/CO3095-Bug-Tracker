import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestRunSavedFilterMutation(SavedFiltersBase):
    """US36 - mutation testing tests for run_saved_filter."""

    # Technique: mutation testing - COR, a 'not' is added to or removed from
    # each user check, and ROR, 'is None' changed to 'is not None'
    def test_user_checks(self):
        user = self.user
        self.user = None
        self.assert_run_error("User not found")
        self.user = user
        user.active = False
        self.assert_run_error("deactivated")
        user.active = True
        user.locked = True
        self.assert_run_error("locked")
        user.locked = False
        self.save()
        self.assertEqual(self.run_filter(), [])

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the role
    # check
    def test_role_check(self):
        self.user.role = "guest"
        self.assert_run_error("Your role cannot")

    # Technique: mutation testing - COR, a 'not' added to the blank check or
    # removed from the dictionary check
    def test_value_checks(self):
        self.assert_run_error("Filter name is required", " ")
        self.bugs = []
        self.assert_run_error("Bugs must be a dictionary")

    # Technique: mutation testing - COR, the 'not' removed from 'not
    # own_filters'
    def test_no_filters(self):
        self.assert_run_error("You have no saved filters")

    # Technique: mutation testing - ROR, 'saved_name is None' changed to 'is
    # not None'
    def test_name_not_found(self):
        self.save("One")
        self.assert_run_error("Saved filter not found: Two", "Two")

    # Technique: mutation testing - ROR, '==' changed to '!=' in
    # find_filter_name, so the wrong filter is run
    def test_right_filter_used(self):
        bug = self.add_bug(status="Closed")
        self.save("One", {"status": "Open"})
        self.save("Two", {"status": "Closed"})
        self.assertEqual(self.run_filter("two"), [bug])
        self.assertEqual(self.run_filter("one"), [])


if __name__ == "__main__":
    unittest.main()
