# US34 - Save and load data
# White-box technique: Statement Coverage
import os
import shutil
import tempfile
import unittest

from source.storage import Storage


class TestStorageStatementCoverage(unittest.TestCase):

    def setUp(self):
        # makes an empty folder for each test so the tests don't affect each other
        self.folder = tempfile.mkdtemp()
        self.path = os.path.join(self.folder, "data.json")

    def tearDown(self):
        shutil.rmtree(self.folder)

    def write_file(self, text):
        with open(self.path, "w") as file:
            file.write(text)

    # Runs lines 24, 26, 28-29 (no error) and 33-35 of save_data
    def test_save_works(self):
        data = {"users": {}, "projects": {}, "bugs": {}}
        self.assertTrue(Storage.save_data(data, self.path))

    # Runs line 25: wrong file type when saving
    def test_save_wrong_file_type(self):
        with self.assertRaises(ValueError):
            Storage.save_data(Storage.empty_data(), "data.txt")

    # Runs line 27: data is not a dictionary
    def test_save_not_dictionary(self):
        with self.assertRaises(ValueError):
            Storage.save_data("not a dictionary", self.path)

    # Runs line 30: a required part is missing
    def test_save_missing_part(self):
        with self.assertRaises(ValueError):
            Storage.save_data({"users": {}}, self.path)

    # Runs line 42: wrong file type when loading
    def test_load_wrong_file_type(self):
        with self.assertRaises(ValueError):
            Storage.load_data("data.txt")

    # Runs lines 48-51: no file
    def test_load_no_file(self):
        message = Storage.load_data(self.path)[1]
        self.assertEqual("No data file found, a new one has been made",
                         message)

    # Runs lines 55-57: empty file
    def test_load_empty_file(self):
        self.write_file("")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was empty, starting with no data",
                         message)

    # Runs lines 62-66 and make_backup (lines 17-18): damaged file
    def test_load_damaged_file(self):
        self.write_file("not json")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was damaged, a backup has been saved",
                         message)

    # Runs lines 70-73: valid JSON but not a dictionary
    def test_load_wrong_format(self):
        self.write_file("123")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was in the wrong format, backup saved",
                         message)

    # Runs lines 79-80 and 82-84: some parts missing
    def test_load_missing_parts(self):
        self.write_file('{"users": {}}')
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Some parts of the data were missing and were added",
                         message)

    # Runs line 86: everything is fine
    def test_load_valid_file(self):
        self.write_file('{"users": {}, "projects": {}, "bugs": {}}')
        self.assertIsNone(Storage.load_data(self.path)[1])


if __name__ == "__main__":
    unittest.main()
