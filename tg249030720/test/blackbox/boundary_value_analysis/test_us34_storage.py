# US34 - Save and load data
# Black-box technique: Boundary Value Analysis

import os
import shutil
import tempfile
import unittest

from source.storage import Storage


class TestStorageBoundaryValues(unittest.TestCase):

    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.path = os.path.join(self.folder, "data.json")

    def tearDown(self):
        shutil.rmtree(self.folder)

    def write_file(self, text):
        with open(self.path, "w") as file:
            file.write(text)

    # On the boundary: name ends in exactly ".json"
    def test_name_exactly_json(self):
        data = {"users": {}, "projects": {}, "bugs": {}}
        self.assertTrue(Storage.save_data(data, self.path))

    # Just below: one letter short of ".json" (saving)
    def test_save_name_one_letter_short(self):
        data = {"users": {}, "projects": {}, "bugs": {}}
        with self.assertRaises(ValueError):
            Storage.save_data(data, os.path.join(self.folder, "data.jso"))

    # Just below: one letter short of ".json" (loading)
    def test_load_name_one_letter_short(self):
        with self.assertRaises(ValueError):
            Storage.load_data(os.path.join(self.folder, "data.jso"))

    # Just above: one extra letter after ".json"
    def test_name_one_letter_extra(self):
        with self.assertRaises(ValueError):
            Storage.load_data(os.path.join(self.folder, "data.jsonx"))

    # Below the boundary: the file does not exist at all
    def test_file_does_not_exist(self):
        message = Storage.load_data(self.path)[1]
        self.assertEqual("No data file found, a new one has been made",
                         message)

    # On the boundary: no characters
    def test_file_zero_characters(self):
        self.write_file("")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was empty, starting with no data",
                         message)

    # Only spaces counts as empty too
    def test_file_only_spaces(self):
        self.write_file("   ")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was empty, starting with no data",
                         message)

    # Just above: 1 character (not empty, but not valid JSON)
    def test_file_one_character(self):
        self.write_file("{")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was damaged, a backup has been saved",
                         message)

    # Smallest valid JSON dictionary: {} (all parts missing)
    def test_file_empty_dictionary(self):
        self.write_file("{}")
        data, message = Storage.load_data(self.path)
        self.assertEqual(Storage.empty_data(), data)
        self.assertEqual("Some parts of the data were missing and were added",
                         message)

    # Smallest valid JSON that is not a dictionary: []
    def test_file_empty_list(self):
        self.write_file("[]")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was in the wrong format, backup saved",
                         message)

    # Edge case: an empty list
    def test_save_empty_list(self):
        with self.assertRaises(ValueError):
            Storage.save_data([], self.path)

    # Just below: 2/3 parts
    def test_save_two_parts(self):
        with self.assertRaises(ValueError):
            Storage.save_data({"users": {}, "projects": {}}, self.path)

    # On the boundary: exactly 3 parts
    def test_save_three_parts(self):
        data = {"users": {}, "projects": {}, "bugs": {}}
        self.assertTrue(Storage.save_data(data, self.path))

    # On the boundary when loading: a file with exactly 3 parts
    def test_load_three_parts(self):
        self.write_file('{"users": {}, "projects": {}, "bugs": {}}')
        message = Storage.load_data(self.path)[1]
        self.assertIsNone(message)

    # Just above: 4 parts (an extra part is allowed)
    def test_save_four_parts(self):
        data = {"users": {}, "projects": {}, "bugs": {}, "extra": {}}
        self.assertTrue(Storage.save_data(data, self.path))

    # A part that exists but is the wrong type so counts as missing
    def test_load_part_wrong_type(self):
        self.write_file('{"users": [], "projects": {}, "bugs": {}}')
        data, message = Storage.load_data(self.path)
        self.assertEqual({}, data["users"])
        self.assertEqual("Some parts of the data were missing and were added",
                         message)


if __name__ == "__main__":
    unittest.main()
