import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.saved_filters_base import SavedFiltersBase


class TestSaveSearchFilterConditions(SavedFiltersBase):
    """US36 - condition testing tests for save_search_filter."""

    # Technique: condition testing - 'user is None' is true, then false
    def test_user_is_none(self):
        user = self.user
        self.user = None
        self.assert_save_error("User not found")
        self.user = user
        self.assertEqual(self.save(), {"status": "Open"})

    # Technique: condition testing - 'not user.active' is true, then false
    def test_user_not_active(self):
        self.user.active = False
        self.assert_save_error("deactivated")
        self.user.active = True
        self.assertEqual(self.save(), {"status": "Open"})

    # Technique: condition testing - 'user.locked' is true, then false
    def test_user_locked(self):
        self.user.locked = True
        self.assert_save_error("locked")
        self.user.locked = False
        self.assertEqual(self.save(), {"status": "Open"})

    # Technique: condition testing - 'user.role not in ROLES' is true, then
    # false
    def test_role_not_allowed(self):
        role = self.user.role
        self.user.role = "guest"
        self.assert_save_error("Your role cannot")
        self.user.role = role
        self.assertEqual(self.save(), {"status": "Open"})

    # Technique: condition testing - the blank name check is true, then false
    def test_name_blank(self):
        self.assert_save_error("Filter name is required", " ")
        self.save("a")
        self.assertEqual(list(self.saved["jen"]), ["a"])

    # Technique: condition testing - the name length check is true, then false
    def test_name_length(self):
        self.assert_save_error("50 characters or fewer", "a" * 51)
        self.save("a" * 50)
        self.assertEqual(list(self.saved["jen"]), ["a" * 50])

    # Technique: condition testing - the name pattern check is true, then false
    def test_name_pattern(self):
        self.assert_save_error("can only have", "a.b")
        self.save("a_B-1 2")
        self.assertEqual(list(self.saved["jen"]), ["a_B-1 2"])

    # Technique: condition testing - 'existing is not None' is false, then true
    # with 'not overwrite' both true and false
    def test_name_used(self):
        self.save("Mine")
        self.assert_save_error("already have", "Mine")
        self.save("Mine", {"status": "Closed"}, overwrite=True)
        self.assertEqual(self.saved["jen"], {"Mine": {"status": "Closed"}})

    # Technique: condition testing - the limit check is false, then true, then
    # 'existing is None' is false
    def test_limit(self):
        for number in range(20):
            self.save(str(number))
        self.assertEqual(len(self.saved["jen"]), 20)
        self.assert_save_error("only save 20 filters", "20")
        self.save("19", overwrite=True)
        self.assertEqual(len(self.saved["jen"]), 20)

    # Technique: condition testing - check_filters: the dictionary and key
    # checks are true, then false
    def test_filters_type_and_keys(self):
        self.assert_save_error("must be a dictionary", filters="Open")
        self.assert_save_error("Filter is not valid", filters={"title": "a"})
        self.assertEqual(self.save(filters={"severity": "low"}),
                         {"severity": "low"})

    # Technique: condition testing - check_filters: 'value is not None' is
    # false, then true with the text check both true and false
    def test_text_filters(self):
        self.assertEqual(self.save("One"), {"status": "Open"})
        self.assert_save_error("Assignee must be text",
                               filters={"assignee": 5})
        self.assertEqual(self.save("Two", {"assignee": "amy"}),
                         {"assignee": "amy"})

    # Technique: condition testing - check_filters: 'value is None' is
    # true, then false, and a blank keyword is an error
    def test_values_skipped(self):
        self.assertEqual(self.save("One", {"status": None, "severity": "low"}),
                         {"severity": "low"})
        self.assert_save_error("Keyword cannot be blank", "Two",
                               {"keyword": " "})
        self.assertEqual(self.save("Two", {"keyword": "login"}),
                         {"keyword": "login"})

    # Technique: condition testing - check_filters: 'not clean' is true, then
    # false
    def test_nothing_set(self):
        self.assert_save_error("At least one filter", filters={})
        self.assertEqual(self.save(), {"status": "Open"})

    # Technique: condition testing - find_filter_name: the comparison is false,
    # then true
    def test_find_filter_name(self):
        self.assertIsNone(BugWorkflow.find_filter_name({"A": {}}, "b"))
        self.assertEqual(BugWorkflow.find_filter_name({"A": {}}, " a "), "A")


if __name__ == "__main__":
    unittest.main()
