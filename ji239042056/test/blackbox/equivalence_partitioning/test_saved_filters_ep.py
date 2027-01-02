import json
import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase
from source.models import User

ROLES = ["team member", "tester", "developer", "project manager", "admin"]


class TestSaveFilterPartitions(SavedFiltersBase):
    """US36 - equivalence partitioning tests for save_search_filter."""

    # Technique: equivalence partitioning - each valid filter on its own
    def test_valid_filters(self):
        cases = [{"status": "Open"}, {"status": ["Open", "Reopened"]},
                 {"severity": "high"}, {"severity": ["low", "critical"]},
                 {"assignee": "dev"}, {"assignee": "unassigned"},
                 {"date_from": "2026-01-01"},
                 {"date_to": "2026-01-31T12:00:00"}, {"keyword": "login"}]
        for filters in cases:
            with self.subTest(filters=filters):
                self.setUp()
                self.assertEqual(self.save("Test", filters), filters)
                self.assertEqual(self.saved, {"jen": {"Test": filters}})

    # Technique: equivalence partitioning - every filter at the same time
    def test_all_filters(self):
        filters = {"status": "Open", "severity": ["high"], "assignee": "dev",
                   "date_from": "2026-01-01", "date_to": "2026-01-31",
                   "keyword": "login"}
        self.assertEqual(self.save(filters=filters), filters)

    # Technique: equivalence partitioning - invalid filters, with the same
    # errors as search_bugs
    def test_invalid_filters(self):
        cases = [(["status"], "must be a dictionary"),
                 ({"priority": "high"}, "Filter is not valid: priority"),
                 ({"status": "Open", "page": 1}, "Filter is not valid: page"),
                 ({"status": "Done"}, "Status is not valid"),
                 ({"status": []}, "Status list is empty"),
                 ({"severity": ["high", "huge"]}, "Severity is not valid"),
                 ({"assignee": " "}, "Assignee cannot be blank"),
                 ({"assignee": 5}, "Assignee must be text"),
                 ({"keyword": ["login"]}, "Keyword must be text"),
                 ({"date_from": "01/01/2026"}, "From date is not a valid"),
                 ({"date_to": "2026-02-30"}, "To date is not a valid"),
                 ({"date_from": "2026-02-01", "date_to": "2026-01-01"},
                  "From date cannot be after")]
        for filters, message in cases:
            with self.subTest(filters=filters):
                self.assert_save_error(message, filters=filters)

    # Technique: equivalence partitioning - filters with nothing in them
    def test_no_filters(self):
        for filters in [{}, {"status": None},
                        {"status": None, "keyword": None}]:
            with self.subTest(filters=filters):
                self.assert_save_error("At least one filter", filters=filters)

    # Technique: equivalence partitioning - invalid class, blank keyword
    def test_blank_keyword(self):
        for filters in [{"keyword": "  "}, {"status": "Open", "keyword": ""}]:
            with self.subTest(filters=filters):
                self.assert_save_error("Keyword cannot be blank",
                                       filters=filters)

    # Technique: equivalence partitioning - empty values are left out when
    # another filter is set
    def test_empty_values_are_not_saved(self):
        self.assertEqual(self.save(filters={"status": "Open", "keyword": None,
                                            "assignee": None}),
                         {"status": "Open"})

    # Technique: equivalence partitioning - valid names, spaces at the ends
    # are removed
    def test_valid_names(self):
        for name in ["Open bugs", "open_bugs", "open-bugs", "2026", "  Mine "]:
            with self.subTest(name=name):
                self.save(name)
                self.assertIn(name.strip(), self.saved["jen"])

    # Technique: equivalence partitioning - invalid names
    def test_invalid_names(self):
        for name in [None, "", "   "]:
            with self.subTest(name=name):
                self.assert_save_error("Filter name is required", name)
        for name in ["bugs!", "a/b", "a.b", "caf\u00e9", "a\nb", "a\tb"]:
            with self.subTest(name=name):
                self.assert_save_error("can only have letters", name)

    # Technique: equivalence partitioning - every role, valid and invalid
    def test_roles(self):
        for role in ROLES:
            with self.subTest(role=role):
                self.user.role = role
                self.save(role)
                self.assertEqual(self.run_filter(role), [])
        self.user.role = "guest"
        self.assert_save_error("Your role cannot save filters", "guest")
        self.assert_run_error("Your role cannot run filters", "admin")

    # Technique: equivalence partitioning - invalid accounts
    def test_invalid_accounts(self):
        self.user.active = False
        self.assert_save_error("deactivated")
        self.user.active = True
        self.user.locked = True
        self.assert_save_error("locked")
        self.user = None
        self.assert_save_error("User not found")

    # Technique: equivalence partitioning - changing the original filters or
    # the returned ones does not change what was saved
    def test_saved_as_a_copy(self):
        filters = {"status": ["Open"]}
        returned = self.save("Test", filters)
        filters["status"].append("Closed")
        filters["keyword"] = "login"
        returned["status"].append("Resolved")
        self.assertEqual(self.saved["jen"]["Test"], {"status": ["Open"]})


class TestRunFilterPartitions(SavedFiltersBase):
    """US36 - equivalence partitioning tests for run_saved_filter."""

    # Technique: equivalence partitioning - each filter is used in the search
    def test_each_filter(self):
        match = self.add_bug(status="In Progress", severity="low",
                             assignee="dev", title="Broken page",
                             created_at="2026-01-20T12:00:00")
        self.add_bug(assignee="tom")
        for filters in [{"status": "In Progress"}, {"severity": ["low"]},
                        {"assignee": "dev"}, {"date_from": "2026-01-15"},
                        {"keyword": "broken"}]:
            with self.subTest(filters=filters):
                self.save(filters=filters, overwrite=True)
                self.assertEqual(self.run_filter(), [match])
        self.save(filters={"date_to": "2026-01-15"}, overwrite=True)
        self.assertEqual(self.run_filter(), [self.bugs["BUG-2"]])

    # Technique: equivalence partitioning - nothing matches the filter
    def test_no_matches(self):
        self.add_bug(status="Closed")
        self.save()
        self.assertEqual(self.run_filter(), [])

    # Technique: equivalence partitioning - bugs added after saving are found
    def test_new_bugs(self):
        self.save()
        self.assertEqual(self.run_filter(), [])
        bug = self.add_bug()
        self.assertEqual(self.run_filter(), [bug])

    # Technique: equivalence partitioning - different ways to type the name
    def test_name_ignores_capitals_and_spaces(self):
        bug = self.add_bug()
        self.save("Open Bugs")
        for name in ["Open Bugs", "open bugs", "OPEN BUGS", " Open bugs "]:
            with self.subTest(name=name):
                self.assertEqual(self.run_filter(name), [bug])

    # Technique: equivalence partitioning - names that cannot be run
    def test_invalid_names(self):
        self.assert_run_error("You have no saved filters")
        self.save()
        self.assert_run_error("Saved filter not found: Other", "Other")
        for name in [None, "", " "]:
            with self.subTest(name=name):
                self.assert_run_error("Filter name is required", name)

    # Technique: equivalence partitioning - users can only run their own
    # filters, and can use the same name as each other
    def test_other_users(self):
        open_bug = self.add_bug()
        closed_bug = self.add_bug(status="Closed")
        self.save("Shared")
        self.save("Only jen")
        self.user = User("sam", "hash", "admin")
        self.assert_run_error("You have no saved filters", "Shared")
        self.save("Shared", {"status": "Closed"})
        self.assertEqual(self.run_filter("Shared"), [closed_bug])
        self.assert_run_error("Saved filter not found", "Only jen")
        self.user = User("jen", "hash", "developer")
        self.assertEqual(self.run_filter("Shared"), [open_bug])

    # Technique: equivalence partitioning - private bugs stay hidden
    def test_private_bugs(self):
        self.add_bug(private=True)
        self.save()
        self.assertEqual(self.run_filter(), [])

    # Technique: equivalence partitioning - invalid accounts
    def test_invalid_accounts(self):
        self.save()
        self.user.active = False
        self.assert_run_error("deactivated")
        self.user.active = True
        self.user.locked = True
        self.assert_run_error("locked")
        self.user = None
        self.assert_run_error("User not found")

    # Technique: equivalence partitioning - bugs is not a dictionary
    def test_bugs_not_a_dictionary(self):
        self.save()
        for bugs in [None, []]:
            with self.subTest(bugs=bugs):
                self.bugs = bugs
                self.assert_run_error("Bugs must be a dictionary")

    # Technique: equivalence partitioning - saved filters that were damaged in
    # the data file
    def test_damaged_filters(self):
        for filters, message in [({"status": "Done"}, "Status is not valid"),
                                 ({"page": 1}, "Filter is not valid: page"),
                                 (None, "must be a dictionary")]:
            with self.subTest(filters=filters):
                self.saved = {"jen": {"Test": filters}}
                self.assert_run_error(
                    "Saved filter Test is not valid: ", "test")
                self.assert_run_error(message, "test")

    # Technique: equivalence partitioning - filters still work after they are
    # saved to JSON and loaded
    def test_filters_after_json(self):
        bug = self.add_bug()
        self.save(filters={"status": ["Open"], "date_to": "2026-01-31"})
        loaded = json.loads(json.dumps(self.saved))
        self.assertEqual(loaded, self.saved)
        self.saved = loaded
        self.assertEqual(self.run_filter(), [bug])


if __name__ == "__main__":
    unittest.main()
