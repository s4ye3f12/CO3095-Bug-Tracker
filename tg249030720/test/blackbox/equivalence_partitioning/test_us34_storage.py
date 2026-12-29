# US34 - Save and load data
# Black-box technique: Equivalence Partitioning

import os
import shutil
import tempfile
import unittest

from source.storage import Storage


class TestStorageEquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        # makes an empty folder for each test so tests don't affect each other
        self.folder = tempfile.mkdtemp()
        self.path = os.path.join(self.folder, "data.json")

    def tearDown(self):
        # deletes the folder and everything inside after each test
        shutil.rmtree(self.folder)

    def write_file(self, text):
        with open(self.path, "w") as file:
            file.write(text)

    # Valid input: path ends in .json and data has all three parts
    def test_save_valid_data(self):
        data = {"users": {}, "projects": {}, "bugs": {}}
        self.assertTrue(Storage.save_data(data, self.path))

    # Invalid input: path does not end in .json
    def test_save_wrong_file_type(self):
        data = {"users": {}, "projects": {}, "bugs": {}}
        with self.assertRaises(ValueError):
            Storage.save_data(data, os.path.join(self.folder, "data.txt"))

    # Invalid input: data is not a dictionary
    def test_save_data_not_dictionary(self):
        with self.assertRaises(ValueError):
            Storage.save_data(["users", "projects", "bugs"], self.path)

    # Invalid input: data is a dictionary however a part is missing
    def test_save_data_missing_part(self):
        with self.assertRaises(ValueError):
            Storage.save_data({"users": {}, "projects": {}}, self.path)

    # Invalid input: path does not end in .json
    def test_load_wrong_file_type(self):
        with self.assertRaises(ValueError):
            Storage.load_data(os.path.join(self.folder, "data.txt"))

    # Invalid inpt: No file yet, a new empty one should be made
    def test_load_no_file(self):
        data, message = Storage.load_data(self.path)
        self.assertEqual(Storage.empty_data(), data)
        self.assertEqual("No data file found, a new one has been made",
                         message)

    # Invalid input: the file exists but is empty
    def test_load_empty_file(self):
        self.write_file("")
        data, message = Storage.load_data(self.path)
        self.assertEqual(Storage.empty_data(), data)
        self.assertEqual("Data file was empty, starting with no data",
                         message)

    # Invalid input: the file is not valid JSON (damaged)
    def test_load_damaged_file(self):
        self.write_file("{this is not json")
        data, message = Storage.load_data(self.path)
        self.assertEqual(Storage.empty_data(), data)
        self.assertEqual("Data file was damaged, a backup has been saved",
                         message)
        self.assertTrue(os.path.exists(self.path + ".backup"))

    # Invalid input: valid JSON but not a dictionary
    def test_load_wrong_format(self):
        self.write_file("[1, 2, 3]")
        data, message = Storage.load_data(self.path)
        self.assertEqual(Storage.empty_data(), data)
        self.assertEqual("Data file was in the wrong format, backup saved",
                         message)

    # Invalid input: a dictionary with some parts missing
    def test_load_missing_parts(self):
        self.write_file('{"users": {"tan": {}}}')
        data, message = Storage.load_data(self.path)
        self.assertEqual({"tan": {}}, data["users"])
        self.assertEqual({}, data["bugs"])
        self.assertEqual("Some parts of the data were missing and were added",
                         message)

    # Valid input: a complete, correct data file
    def test_load_valid_file(self):
        self.write_file('{"users": {}, "projects": {}, "bugs": {}}')
        data, message = Storage.load_data(self.path)
        self.assertEqual(Storage.empty_data(), data)
        self.assertIsNone(message)


if __name__ == "__main__":
    unittest.main()