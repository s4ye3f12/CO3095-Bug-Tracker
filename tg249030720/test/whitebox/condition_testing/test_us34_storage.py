# US34 - Save and load data
# White-box technique: Condition Testing
# Line 78: A or B, where
#   A = key not in data
#   B = not isinstance(data[key], dict)

import os
import shutil
import tempfile
import unittest

from source.storage import Storage


class TestStorageConditionTesting(unittest.TestCase):

    def setUp(self):
        # makes an empty folder for each test so tests don't affect each other
        self.folder = tempfile.mkdtemp()
        self.path = os.path.join(self.folder, "data.json")

    def tearDown(self):
        shutil.rmtree(self.folder)

    def write_file(self, text):
        with open(self.path, "w") as file:
            file.write(text)

    # A = True, B is skipped
    def test_condition_a_true(self):
        self.write_file('{"users": {}, "projects": {}}')
        data, message = Storage.load_data(self.path)
        self.assertEqual({}, data["bugs"])
        self.assertEqual("Some parts of the data were missing and were added",
                         message)

    # A = False, B = True
    def test_condition_a_false_b_true(self):
        self.write_file('{"users": {}, "projects": {}, "bugs": []}')
        data, message = Storage.load_data(self.path)
        self.assertEqual({}, data["bugs"])
        self.assertEqual("Some parts of the data were missing and were added",
                         message)

    # A = False, B = False
    def test_condition_a_false_b_false(self):
        self.write_file('{"users": {}, "projects": {}, "bugs": {}}')
        data, message = Storage.load_data(self.path)
        self.assertIsNone(message)

    # Line 24/41: path ends in .json = False (no error)
    def test_json_condition_false(self):
        data = {"users": {}, "projects": {}, "bugs": {}}
        self.assertTrue(Storage.save_data(data, self.path))

    # Line 24: path ends in .json = True (error when saving)
    def test_save_json_condition_true(self):
        with self.assertRaises(ValueError):
            Storage.save_data(Storage.empty_data(), "data.py")

    # Line 41: path ends in .json = True (error when loading)
    def test_load_json_condition_true(self):
        with self.assertRaises(ValueError):
            Storage.load_data("data.py")

    # Line 26: data is not a dictionary = True
    def test_dict_condition_true(self):
        with self.assertRaises(ValueError):
            Storage.save_data(42, self.path)

    # Line 29: key not in data = True
    def test_key_condition_true(self):
        with self.assertRaises(ValueError):
            Storage.save_data({"projects": {}, "bugs": {}}, self.path)

    # Line 54: text is empty = True
    def test_empty_condition_true(self):
        self.write_file("")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was empty, starting with no data",
                         message)

    # Line 54 False and the JSON error path
    def test_empty_condition_false(self):
        self.write_file("oops")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was damaged, a backup has been saved",
                         message)

    # Line 69: not a dictionary = True
    def test_not_dict_condition_true(self):
        self.write_file("[]")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was in the wrong format, backup saved",
                         message)

    # Line 45: the file does not exist
    def test_file_missing_condition(self):
        message = Storage.load_data(self.path)[1]
        self.assertEqual("No data file found, a new one has been made",
                         message)


if __name__ == "__main__":
    unittest.main()
