import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase


class TestRunSavedFilterConditions(SavedFiltersBase):
    """US36 - condition testing tests for run_saved_filter."""

    def setUp(self):
        super().setUp()
        self.saved = {"jen": {"My filter": {"status": "Open"}}}

    # Technique: condition testing - 'user is None' is true, then false
    def test_user_is_none(self):
        user = self.user
        self.user = None
        self.assert_run_error("User not found")
        self.user = user
        self.assertEqual(self.run_filter(), [])

    # Technique: condition testing - 'not user.active' is true, then false
    def test_user_not_active(self):
        self.user.active = False
        self.assert_run_error("deactivated")
        self.user.active = True
        self.assertEqual(self.run_filter(), [])

    # Technique: condition testing - 'user.locked' is true, then false
    def test_user_locked(self):
        self.user.locked = True
        self.assert_run_error("locked")
        self.user.locked = False
        self.assertEqual(self.run_filter(), [])

    # Technique: condition testing - 'user.role not in ROLES' is true, then
    # false
    def test_role_not_allowed(self):
        role = self.user.role
        self.user.role = "guest"
        self.assert_run_error("Your role cannot")
        self.user.role = role
        self.assertEqual(self.run_filter(), [])

    # Technique: condition testing - the blank name check is true, then false
    def test_name_blank(self):
        self.assert_run_error("Filter name is required", " ")
        self.assertEqual(self.run_filter(), [])

    # Technique: condition testing - 'not isinstance(bugs, dict)' is true, then
    # false
    def test_bugs_not_a_dictionary(self):
        self.bugs = []
        self.assert_run_error("Bugs must be a dictionary")
        self.bugs = {}
        self.assertEqual(self.run_filter(), [])

    # Technique: condition testing - 'not own_filters' is true for no entry and
    # an empty entry, then false
    def test_no_filters(self):
        self.saved = {}
        self.assert_run_error("You have no saved filters")
        self.saved = {"jen": {}}
        self.assert_run_error("You have no saved filters")
        self.save()
        self.assertEqual(self.run_filter(), [])

    # Technique: condition testing - 'saved_name is None' is true, then false
    def test_name_not_found(self):
        bug = self.add_bug()
        self.assert_run_error("Saved filter not found: Other", " Other ")
        self.assertEqual(self.run_filter("MY FILTER"), [bug])


if __name__ == "__main__":
    unittest.main()
