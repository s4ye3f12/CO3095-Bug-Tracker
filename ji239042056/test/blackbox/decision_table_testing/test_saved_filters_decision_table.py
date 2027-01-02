import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase

# Rule                         | R1  | R2  | R3  | R4
# -----------------------------|-----|-----|-----|-----
# The user has this name saved | No  | No  | Yes | Yes
# Overwrite is on              | No  | Yes | No  | Yes
# -----------------------------|-----|-----|-----|-----
# A new filter is added        | X   | X   |     |
# The old filter is replaced   |     |     |     | X
# Error, old filter is kept    |     |     | X   |

OLD = {"status": "Open"}
NEW = {"severity": ["high"]}


class TestSavedFiltersDecisionTable(SavedFiltersBase):
    """US36 - decision table tests, overwrite vs existing name."""

    # the same name can be typed in different ways
    SAME_NAMES = ["My filter", "MY FILTER", " my filter "]

    def setUp(self):
        super().setUp()
        self.save("My filter", OLD)

    # Technique: decision table - R1, new name without overwrite
    def test_rule_1(self):
        self.assertEqual(self.save("Other", NEW), NEW)
        self.assertEqual(self.saved["jen"], {"My filter": OLD, "Other": NEW})

    # Technique: decision table - R2, new name with overwrite
    def test_rule_2(self):
        self.assertEqual(self.save("Other", NEW, overwrite=True), NEW)
        self.assertEqual(self.saved["jen"], {"My filter": OLD, "Other": NEW})

    # Technique: decision table - R3, existing name without overwrite
    def test_rule_3(self):
        for name in self.SAME_NAMES:
            with self.subTest(name=name):
                self.assert_save_error("already have a filter", name, NEW)

    # Technique: decision table - R4, existing name with overwrite, the name
    # is saved the way it was typed the second time
    def test_rule_4(self):
        for name in self.SAME_NAMES:
            with self.subTest(name=name):
                self.setUp()
                self.assertEqual(self.save(name, NEW, overwrite=True), NEW)
                self.assertEqual(self.saved["jen"], {name.strip(): NEW})

    # Technique: decision table - R4 with filters that are not valid, the old
    # filter is kept
    def test_rule_4_with_invalid_filters(self):
        self.assert_save_error("Status is not valid", "My filter",
                               {"status": "Done"}, overwrite=True)


if __name__ == "__main__":
    unittest.main()
