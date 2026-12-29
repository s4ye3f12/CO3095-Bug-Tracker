# US34 - Save and load data
# White-box technique: Symbolic Execution
import os
import shutil
import tempfile
import unittest

from source.storage import Storage


class TestStorageSymbolic(unittest.TestCase):

    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.path = os.path.join(self.folder, "data.json")

    def tearDown(self):
        shutil.rmtree(self.folder)

    def write_file(self, text):
        with open(self.path, "w") as file:
            file.write(text)

    # Path 1:not path.endswith(".json")
    def test_path_1(self):
        with self.assertRaises(ValueError):
            Storage.load_data("data.txt")

    # Path 2: .json AND file does not exist
    def test_path_2(self):
        message = Storage.load_data(self.path)[1]
        self.assertEqual("No data file found, a new one has been made",
                         message)

    # Path 3: .json AND exists AND text.strip() == ""
    def test_path_3(self):
        self.write_file("")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was empty, starting with no data",
                         message)

    # Path 4: .json AND exists AND not empty AND not valid JSON
    def test_path_4(self):
        self.write_file("{")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was damaged, a backup has been saved",
                         message)

    # Path 5: .json, exists, not empty AND valid JSON AND not a dictionary
    def test_path_5(self):
        self.write_file("[]")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was in the wrong format, backup saved",
                         message)

    # Path 6: as above AND a dictionary AND a part is missing
    def test_path_6(self):
        self.write_file("{}")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Some parts of the data were missing and were added",
                         message)

    # Path 7: as above AND a dictionary AND all parts present
    def test_path_7(self):
        self.write_file('{"users": {}, "projects": {}, "bugs": {}}')
        self.assertIsNone(Storage.load_data(self.path)[1])


if __name__ == "__main__":
    unittest.main()
