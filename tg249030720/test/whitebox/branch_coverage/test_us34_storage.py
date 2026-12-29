# US34 - Save and load data
# White-box technique: Branch Coverage

import os
import shutil
import tempfile
import unittest

from source.storage import Storage


class TestStorageBranchCoverage(unittest.TestCase):

    def setUp(self):
        # makes an empty folder so the tests don't affect each other
        self.folder = tempfile.mkdtemp()
        self.path = os.path.join(self.folder, "data.json")

    def tearDown(self):
        shutil.rmtree(self.folder)

    def write_file(self, text):
        with open(self.path, "w") as file:
            file.write(text)

    # Line 24 True: path does not end in .json
    def test_save_path_branch_true(self):
        with self.assertRaises(ValueError):
            Storage.save_data(Storage.empty_data(), "data.csv")

    # Line 24 False, line 26 True: data is not a dictionary
    def test_save_dict_branch_true(self):
        with self.assertRaises(ValueError):
            Storage.save_data(None, self.path)

    # Line 26 False, line 29 True: "projects" is missing
    def test_save_missing_key_branch_true(self):
        with self.assertRaises(ValueError):
            Storage.save_data({"users": {}, "bugs": {}}, self.path)

    # Line 29 False for every key, loop on line 28 finishes normally
    def test_save_all_branches_false(self):
        data = {"users": {}, "projects": {}, "bugs": {}}
        self.assertTrue(Storage.save_data(data, self.path))


    # Line 41 True: path does not end in .json
    def test_load_path_branch_true(self):
        with self.assertRaises(ValueError):
            Storage.load_data("data.csv")

    # Line 41 False, try on line 45 fails: file not found
    def test_load_file_not_found_branch(self):
        message = Storage.load_data(self.path)[1]
        self.assertEqual("No data file found, a new one has been made",
                         message)

    # Try on line 45 works, line 54 True: file is empty
    def test_load_empty_branch_true(self):
        self.write_file("  ")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was empty, starting with no data",
                         message)

    # Line 54 False, try on line 60 fails: not valid JSON
    def test_load_json_error_branch(self):
        self.write_file("{{")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was damaged, a backup has been saved",
                         message)

    # Try on line 60 works, line 69 True: JSON is not a dictionary
    def test_load_not_dict_branch_true(self):
        self.write_file('"just text"')
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was in the wrong format, backup saved",
                         message)

    # Line 69 False, line 78 True, line 81 True: a part is missing
    def test_load_missing_branch_true(self):
        self.write_file('{"users": {}, "projects": {}}')
        data, message = Storage.load_data(self.path)
        self.assertEqual({}, data["bugs"])
        self.assertEqual("Some parts of the data were missing and were added",
                         message)

    # Line 78 False for every key, line 81 False: nothing missing
    def test_load_missing_branch_false(self):
        self.write_file('{"users": {}, "projects": {}, "bugs": {}}')
        self.assertIsNone(Storage.load_data(self.path)[1])


if __name__ == "__main__":
    unittest.main()
