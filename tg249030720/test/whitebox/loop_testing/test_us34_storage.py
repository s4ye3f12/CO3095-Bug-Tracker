# US34 - Save and load data
# White-box technique: Loop Testing
# storage.py has two simple loops over REQUIRED_KEYS (3 items):
# line 28 in save_data: stops early if a key is missing
# line 77 in load_data: always goes through all 3 keys
# Skipping a loop entirely (0 passes) is not possible because REQUIRED_KEYS always has 3 items, so we test 1, 2 and 3 passes.

import os
import shutil
import tempfile
import unittest

from source.storage import Storage


class TestStorageLoopTesting(unittest.TestCase):

    def setUp(self):
        # makes an empty folder for each test so tests don't affect each other
        self.folder = tempfile.mkdtemp()
        self.path = os.path.join(self.folder, "data.json")

    def tearDown(self):
        shutil.rmtree(self.folder)

    def write_file(self, text):
        with open(self.path, "w") as file:
            file.write(text)

# save loop testing

    # 1 pass: "users" is missing, so the loop stops straight away
    def test_save_loop_one_pass(self):
        with self.assertRaises(ValueError) as error:
            Storage.save_data({"projects": {}, "bugs": {}}, self.path)
        self.assertEqual("Data is missing users", str(error.exception))

    # 2 passes: "projects" is missing
    def test_save_loop_two_passes(self):
        with self.assertRaises(ValueError) as error:
            Storage.save_data({"users": {}, "bugs": {}}, self.path)
        self.assertEqual("Data is missing projects", str(error.exception))

    # 3 passes, stopped on the last one: "bugs" is missing
    def test_save_loop_three_passes_stopped(self):
        with self.assertRaises(ValueError) as error:
            Storage.save_data({"users": {}, "projects": {}}, self.path)
        self.assertEqual("Data is missing bugs", str(error.exception))

    # 3 full passes: nothing missing, loop ends normally
    def test_save_loop_all_passes(self):
        data = {"users": {}, "projects": {}, "bugs": {}}
        self.assertTrue(Storage.save_data(data, self.path))

# load loop testing

    # All 3 passes, nothing missing
    def test_load_loop_nothing_missing(self):
        self.write_file('{"users": {}, "projects": {}, "bugs": {}}')
        self.assertIsNone(Storage.load_data(self.path)[1])

    # Missing part found on the 1st pass only
    def test_load_loop_first_missing(self):
        self.write_file('{"projects": {}, "bugs": {}}')
        data = Storage.load_data(self.path)[0]
        self.assertEqual({}, data["users"])

    # Missing part found on the 2nd pass only
    def test_load_loop_second_missing(self):
        self.write_file('{"users": {}, "bugs": {}}')
        data = Storage.load_data(self.path)[0]
        self.assertEqual({}, data["projects"])

    # Missing part found on the 3rd (last) pass only
    def test_load_loop_third_missing(self):
        self.write_file('{"users": {}, "projects": {}}')
        data = Storage.load_data(self.path)[0]
        self.assertEqual({}, data["bugs"])

    # Missing parts found on every pass
    def test_load_loop_all_missing(self):
        self.write_file("{}")
        data = Storage.load_data(self.path)[0]
        self.assertEqual(Storage.empty_data(), data)


if __name__ == "__main__":
    unittest.main()
