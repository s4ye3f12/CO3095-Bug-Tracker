import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.saved_filters_base import SavedFiltersBase


# Each test fails if the change in its comment is made to the code. ABS changes
# the sign or size of a number, AOR changes an arithmetic operator, ROR changes
# a comparison, COR changes and, or and not, and UOI adds 1, takes away 1 or
# adds a not.
class TestSaveSearchFilterMutation(SavedFiltersBase):
    """US36 - mutation testing tests for save_search_filter."""

    # Technique: mutation testing - COR, a 'not' is added to or removed from
    # each user check, and ROR, 'is None' changed to 'is not None'
    def test_user_checks(self):
        user = self.user
        self.user = None
        self.assert_save_error("User not found")
        self.user = user
        user.active = False
        self.assert_save_error("deactivated")
        user.active = True
        user.locked = True
        self.assert_save_error("locked")
        user.locked = False
        self.assertEqual(self.save(), {"status": "Open"})

    # Technique: mutation testing - ROR, 'not in' changed to 'in' for the role
    # check
    def test_role_check(self):
        self.user.role = "guest"
        self.assert_save_error("Your role cannot")

    # Technique: mutation testing - ROR, 'len(name) > 50' changed to '>=', '<'
    # or '==', and UOI, 50 changed to 49 or 51
    def test_name_limit(self):
        self.save("a" * 50)
        self.assertEqual(list(self.saved["jen"]), ["a" * 50])
        self.assert_save_error("50 characters", "a" * 51)
        self.assert_save_error("50 characters", "a" * 52)

    # Technique: mutation testing - ROR, 'len(own_filters) >= 20' changed to
    # '>', '<' or '==', and UOI, 20 changed to 19 or 21
    def test_filter_limit(self):
        for number in range(20):
            self.save(str(number))
        self.assertEqual(len(self.saved["jen"]), 20)
        self.assert_save_error("only save 20 filters", "New")
        self.saved["jen"]["Extra"] = {"status": "Open"}
        self.assert_save_error("only save 20 filters", "New")

    # Technique: mutation testing - COR, 'and' changed to 'or' in the limit
    # check, and ROR, 'existing is None' changed to 'is not None'
    def test_replace_at_limit(self):
        for number in range(20):
            self.save(str(number))
        self.save("5", {"status": "Closed"}, overwrite=True)
        self.assertEqual(self.saved["jen"]["5"], {"status": "Closed"})

    # Technique: mutation testing - COR, 'and' changed to 'or' or the 'not'
    # removed in the overwrite check
    def test_overwrite(self):
        self.save("One", overwrite=True)
        self.save("Two", overwrite=False)
        self.assert_save_error("already have", "ONE")
        self.save("ONE", overwrite=True)
        self.assertEqual(list(self.saved["jen"]), ["Two", "ONE"])

    # Technique: mutation testing - COR, the 'not' removed from the pattern
    # check or added to the blank check
    def test_name_checks(self):
        self.assert_save_error("Filter name is required", " ")
        self.assert_save_error("can only have", "Mine!")

    # Technique: mutation testing - COR, the 'not' removed from the dictionary
    # check, and ROR, 'not in FILTER_KEYS' changed to 'in'
    def test_filters_checks(self):
        self.assert_save_error("must be a dictionary", filters=["status"])
        self.assert_save_error("Filter is not valid", filters={"title": "a"})

    # Technique: mutation testing - COR, 'and' changed to 'or' or the 'not'
    # removed in the text check, and ROR, 'is not None' changed to 'is None'
    def test_text_filters(self):
        self.assert_save_error("Assignee must be text",
                               filters={"assignee": 5})
        filters = {"assignee": "amy", "keyword": "login"}
        self.assertEqual(self.save(filters=filters), filters)

    # Technique: mutation testing - ROR, 'value is None' changed to 'is
    # not None', and COR, the 'not' removed from 'not clean'
    def test_empty_values(self):
        self.assert_save_error("Keyword cannot be blank",
                               filters={"status": "Open", "keyword": " "})
        self.assertEqual(self.save(filters={"status": None,
                                            "keyword": "login"}),
                         {"keyword": "login"})
        self.assert_save_error("At least one filter", "Two",
                               {"status": None})

    # Technique: mutation testing - ROR, '==' changed to '!=' in
    # find_filter_name
    def test_find_name(self):
        own_filters = {"One": {}, "Two": {}}
        self.assertEqual(BugWorkflow.find_filter_name(own_filters, "two"),
                         "Two")
        self.assertIsNone(BugWorkflow.find_filter_name(own_filters, "six"))


if __name__ == "__main__":
    unittest.main()
