import unittest

from ji239042056.test.saved_filters_base import SavedFiltersBase

EVERY_FILTER = {"status": ["Open", "Closed"], "severity": "high",
                "assignee": "amy", "date_from": "2026-01-01",
                "date_to": "2026-01-31", "keyword": "login"}


# The frames are numbered in the same order as the choices in
# save_search_filter.txt
class TestSaveFilterCategoryPartition(SavedFiltersBase):
    """US36 - category partition tests for save_search_filter."""

    def fill(self, amount):
        for number in range(amount):
            self.save("Filter " + str(number))

    # Technique: category partition - frame 1 <error>, User account = not found
    def test_frame_1(self):
        self.user = None
        self.assert_save_error("User not found")

    # Technique: category partition - frame 2 <error>, User account =
    # deactivated
    def test_frame_2(self):
        self.user.active = False
        self.assert_save_error("deactivated")

    # Technique: category partition - frame 3 <error>, User account = locked
    def test_frame_3(self):
        self.user.locked = True
        self.assert_save_error("locked")

    # Technique: category partition - frame 4 <error>, User role = not a real
    # role
    def test_frame_4(self):
        self.user.role = "guest"
        self.assert_save_error("Your role cannot")

    # Technique: category partition - frame 5 <error>, Filter name = blank
    def test_frame_5(self):
        self.assert_save_error("Filter name is required", " ")

    # Technique: category partition - frame 6 <error>, Filter name = over 50
    # characters
    def test_frame_6(self):
        self.assert_save_error("50 characters or fewer", "a" * 51)

    # Technique: category partition - frame 7 <error>, Filter name = has
    # characters that are not allowed
    def test_frame_7(self):
        self.assert_save_error("can only have", "Mine!")

    # Technique: category partition - frame 8 <single>, Filter name = has
    # spaces around it
    def test_frame_8(self):
        self.save(" Mine ")
        self.assertEqual(self.saved, {"jen": {"Mine": {"status": "Open"}}})

    # Technique: category partition - frame 9 <error>, Filters = not a
    # dictionary
    def test_frame_9(self):
        self.assert_save_error("must be a dictionary", filters=["Open"])

    # Technique: category partition - frame 10 <error>, Filters = unknown
    # filter
    def test_frame_10(self):
        self.assert_save_error("Filter is not valid", filters={"title": "a"})

    # Technique: category partition - frame 11 <error>, Filters = assignee or
    # keyword is not text
    def test_frame_11(self):
        for key in ["assignee", "keyword"]:
            with self.subTest(key=key):
                self.assert_save_error("must be text", filters={key: 1})

    # Technique: category partition - frame 12 <error>, Filters = value is not
    # valid
    def test_frame_12(self):
        self.assert_save_error("Status is not valid",
                               filters={"status": "Done"})

    # Technique: category partition - frame 13 <error>, Filters = keyword is
    # blank
    def test_frame_13(self):
        self.assert_save_error("Keyword cannot be blank",
                               filters={"keyword": " "})

    # Technique: category partition - frame 14 <error>, Filters = none are set
    def test_frame_14(self):
        self.assert_save_error("At least one filter", filters={"status": None})

    # Technique: category partition - frame 15 <error>, Overwrite = False when
    # the name is in use
    def test_frame_15(self):
        self.save("Mine")
        self.assert_save_error("already have a filter", "MINE")

    # Technique: category partition - frame 16 <error>, Saved filters = 20 and
    # the name is new
    def test_frame_16(self):
        self.fill(20)
        self.assert_save_error("only save 20 filters", "Mine")

    # Technique: category partition - frame 17, User account = working, User
    # role = real role, Filter name = valid, Filters = one, Filter name in use
    # = no, Overwrite = False, Saved filters = fewer than 20
    def test_frame_17(self):
        self.assertEqual(self.save("Mine", {"status": "Open"}),
                         {"status": "Open"})
        self.assertEqual(self.saved["jen"]["Mine"], {"status": "Open"})
        self.assertEqual(len(self.saved["jen"]), 1)

    # Technique: category partition - frame 18, User account = working, User
    # role = real role, Filter name = valid, Filters = one, Filter name in use
    # = no, Overwrite = True, Saved filters = fewer than 20
    def test_frame_18(self):
        self.assertEqual(self.save("Mine", {"status": "Open"}, overwrite=True),
                         {"status": "Open"})
        self.assertEqual(self.saved["jen"]["Mine"], {"status": "Open"})
        self.assertEqual(len(self.saved["jen"]), 1)

    # Technique: category partition - frame 19, User account = working, User
    # role = real role, Filter name = valid, Filters = one, Filter name in use
    # = yes, with the same capitals, Overwrite = True, Saved filters = 20 and
    # one is replaced
    def test_frame_19(self):
        self.fill(19)
        self.save("Mine", {"severity": "low"})
        self.assertEqual(self.save("Mine", {"status": "Open"}, overwrite=True),
                         {"status": "Open"})
        self.assertEqual(self.saved["jen"]["Mine"], {"status": "Open"})
        self.assertEqual(len(self.saved["jen"]), 20)

    # Technique: category partition - frame 20, User account = working, User
    # role = real role, Filter name = valid, Filters = one, Filter name in use
    # = yes, with the same capitals, Overwrite = True, Saved filters = fewer
    # than 20
    def test_frame_20(self):
        self.save("Mine", {"severity": "low"})
        self.assertEqual(self.save("Mine", {"status": "Open"}, overwrite=True),
                         {"status": "Open"})
        self.assertEqual(self.saved["jen"]["Mine"], {"status": "Open"})
        self.assertEqual(len(self.saved["jen"]), 1)

    # Technique: category partition - frame 21, User account = working, User
    # role = real role, Filter name = valid, Filters = one, Filter name in use
    # = yes, with different capitals, Overwrite = True, Saved filters = 20 and
    # one is replaced
    def test_frame_21(self):
        self.fill(19)
        self.save("MINE", {"severity": "low"})
        self.assertEqual(self.save("Mine", {"status": "Open"}, overwrite=True),
                         {"status": "Open"})
        self.assertEqual(self.saved["jen"]["Mine"], {"status": "Open"})
        self.assertEqual(len(self.saved["jen"]), 20)

    # Technique: category partition - frame 22, User account = working, User
    # role = real role, Filter name = valid, Filters = one, Filter name in use
    # = yes, with different capitals, Overwrite = True, Saved filters = fewer
    # than 20
    def test_frame_22(self):
        self.save("MINE", {"severity": "low"})
        self.assertEqual(self.save("Mine", {"status": "Open"}, overwrite=True),
                         {"status": "Open"})
        self.assertEqual(self.saved["jen"]["Mine"], {"status": "Open"})
        self.assertEqual(len(self.saved["jen"]), 1)

    # Technique: category partition - frame 23, User account = working, User
    # role = real role, Filter name = valid, Filters = all of them, Filter name
    # in use = no, Overwrite = False, Saved filters = fewer than 20
    def test_frame_23(self):
        self.assertEqual(self.save("Mine", EVERY_FILTER),
                         EVERY_FILTER)
        self.assertEqual(self.saved["jen"]["Mine"], EVERY_FILTER)
        self.assertEqual(len(self.saved["jen"]), 1)

    # Technique: category partition - frame 24, User account = working, User
    # role = real role, Filter name = valid, Filters = all of them, Filter name
    # in use = no, Overwrite = True, Saved filters = fewer than 20
    def test_frame_24(self):
        self.assertEqual(self.save("Mine", EVERY_FILTER, overwrite=True),
                         EVERY_FILTER)
        self.assertEqual(self.saved["jen"]["Mine"], EVERY_FILTER)
        self.assertEqual(len(self.saved["jen"]), 1)

    # Technique: category partition - frame 25, User account = working, User
    # role = real role, Filter name = valid, Filters = all of them, Filter name
    # in use = yes, with the same capitals, Overwrite = True, Saved filters =
    # 20 and one is replaced
    def test_frame_25(self):
        self.fill(19)
        self.save("Mine", {"severity": "low"})
        self.assertEqual(self.save("Mine", EVERY_FILTER, overwrite=True),
                         EVERY_FILTER)
        self.assertEqual(self.saved["jen"]["Mine"], EVERY_FILTER)
        self.assertEqual(len(self.saved["jen"]), 20)

    # Technique: category partition - frame 26, User account = working, User
    # role = real role, Filter name = valid, Filters = all of them, Filter name
    # in use = yes, with the same capitals, Overwrite = True, Saved filters =
    # fewer than 20
    def test_frame_26(self):
        self.save("Mine", {"severity": "low"})
        self.assertEqual(self.save("Mine", EVERY_FILTER, overwrite=True),
                         EVERY_FILTER)
        self.assertEqual(self.saved["jen"]["Mine"], EVERY_FILTER)
        self.assertEqual(len(self.saved["jen"]), 1)

    # Technique: category partition - frame 27, User account = working, User
    # role = real role, Filter name = valid, Filters = all of them, Filter name
    # in use = yes, with different capitals, Overwrite = True, Saved filters =
    # 20 and one is replaced
    def test_frame_27(self):
        self.fill(19)
        self.save("MINE", {"severity": "low"})
        self.assertEqual(self.save("Mine", EVERY_FILTER, overwrite=True),
                         EVERY_FILTER)
        self.assertEqual(self.saved["jen"]["Mine"], EVERY_FILTER)
        self.assertEqual(len(self.saved["jen"]), 20)

    # Technique: category partition - frame 28, User account = working, User
    # role = real role, Filter name = valid, Filters = all of them, Filter name
    # in use = yes, with different capitals, Overwrite = True, Saved filters =
    # fewer than 20
    def test_frame_28(self):
        self.save("MINE", {"severity": "low"})
        self.assertEqual(self.save("Mine", EVERY_FILTER, overwrite=True),
                         EVERY_FILTER)
        self.assertEqual(self.saved["jen"]["Mine"], EVERY_FILTER)
        self.assertEqual(len(self.saved["jen"]), 1)


if __name__ == "__main__":
    unittest.main()
