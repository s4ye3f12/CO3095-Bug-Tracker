# US34 - Save and load data
# White-box technique: Concolic Testing
import os
import shutil
import tempfile
import unittest

from source.storage import Storage


class TestStorageConcolic(unittest.TestCase):

    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.path = os.path.join(self.folder, "data.json")

    def tearDown(self):
        shutil.rmtree(self.folder)

    def write_file(self, text):
        with open(self.path, "w") as file:
            file.write(text)

    # Run 1: starting input, a complete file (all parts present)
    def test_run_1(self):
        self.write_file('{"users": {}, "projects": {}, "bugs": {}}')
        self.assertIsNone(Storage.load_data(self.path)[1])

    # Run 2: flip "all parts present" -> a part is missing
    def test_run_2(self):
        self.write_file('{"users": {}}')
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Some parts of the data were missing and were added",
                         message)

    # Run 3: flip "is a dictionary" -> a list
    def test_run_3(self):
        self.write_file("[1]")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was in the wrong format, backup saved",
                         message)

    # Run 4: flip "valid JSON" -> not JSON
    def test_run_4(self):
        self.write_file("abc")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was damaged, a backup has been saved",
                         message)

    # Run 5: flip "not empty" -> empty file
    def test_run_5(self):
        self.write_file("   ")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was empty, starting with no data",
                         message)

    # Run 6: flip "file exists" -> no file
    def test_run_6(self):
        message = Storage.load_data(self.path)[1]
        self.assertEqual("No data file found, a new one has been made",
                         message)

    # Run 7: flip "ends in .json" -> other ending
    def test_run_7(self):
        with self.assertRaises(ValueError):
            Storage.load_data("data.txt")


if __name__ == "__main__":
    unittest.main()
