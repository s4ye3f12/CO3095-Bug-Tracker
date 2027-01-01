# US34 - Save and load data
# Black-box technique: Category Partition
# The categories and choices for load_data are in us34_load_data.txt, TSLGenerator made 9 test frames from it, so there is one test per frame.
import os
import shutil
import tempfile
import unittest

from source.storage import Storage


class TestStorageCategoryPartition(unittest.TestCase):

    def setUp(self):
        # makes an empty folder for each test so tests don't affect each other.
        self.folder = tempfile.mkdtemp()
        self.path = os.path.join(self.folder, "data.json")

    def tearDown(self):
        shutil.rmtree(self.folder)

    def write_file(self, text):
        with open(self.path, "w") as file:
            file.write(text)

    # Test frame 1 <error>: File name = other ending
    def test_frame_1_other_ending(self):
        with self.assertRaises(ValueError):
            Storage.load_data(os.path.join(self.folder, "data.txt"))

    # Test frame 2 <single>: File state = does not exist
    def test_frame_2_does_not_exist(self):
        message = Storage.load_data(self.path)[1]
        self.assertEqual("No data file found, a new one has been made",
                         message)

    # Test frame 3 <single>: File contents = empty or only spaces
    def test_frame_3_empty(self):
        self.write_file("  ")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was empty, starting with no data",
                         message)

    # Test frame 4 <single>: File contents = not valid JSON
    def test_frame_4_not_json(self):
        self.write_file("users: none")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was damaged, a backup has been saved",
                         message)

    # Test frame 5 <single>: File contents = JSON but not a dictionary
    def test_frame_5_not_dictionary(self):
        self.write_file("true")
        message = Storage.load_data(self.path)[1]
        self.assertEqual("Data file was in the wrong format, backup saved",
                         message)

    # Test frame 6 <single>: Parts in the dictionary = no parts at all
    def test_frame_6_no_parts(self):
        self.write_file("{}")
        data, message = Storage.load_data(self.path)
        self.assertEqual(Storage.empty_data(), data)
        self.assertEqual("Some parts of the data were missing and were added",
                         message)

    # Test frame 7: ends in json, exists, a dictionary, all three parts
    def test_frame_7_all_parts(self):
        self.write_file('{"users": {}, "projects": {}, "bugs": {}}')
        data, message = Storage.load_data(self.path)
        self.assertEqual(Storage.empty_data(), data)
        self.assertIsNone(message)

    # Test frame 8: ends in json, exists, a dictionary, some parts missing
    def test_frame_8_some_missing(self):
        self.write_file('{"users": {}}')
        data, message = Storage.load_data(self.path)
        self.assertEqual({}, data["projects"])
        self.assertEqual("Some parts of the data were missing and were added",
                         message)

    # Test frame 9: ends in json, exists, a dictionary, part has wrong type
    def test_frame_9_wrong_type(self):
        self.write_file('{"users": {}, "projects": "none", "bugs": {}}')
        data, message = Storage.load_data(self.path)
        self.assertEqual({}, data["projects"])
        self.assertEqual("Some parts of the data were missing and were added",
                         message)


if __name__ == "__main__":
    unittest.main()
