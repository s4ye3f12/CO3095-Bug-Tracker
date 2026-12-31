# US21 - Black-box testing: Boundary Value Analysis
# Tool: unittest (run with coverage)
# Username length must be 3-20 and password length at least 8, so we test
# just below, on and just above each boundary.
import unittest

from source.us21_user_accounts import UserManager


class TestUS21BoundaryValueAnalysis(unittest.TestCase):

    def setUp(self):
        self.um = UserManager()
        self.um.create_user(None, "admin1", "password1", "admin")

    # Username length 2 (just below minimum) -> rejected
    def test_username_length_2(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", "ab", "password1", "tester")

    # Username length 3 (minimum) -> accepted
    def test_username_length_3(self):
        self.assertTrue(self.um.create_user("admin1", "abc", "password1",
                                            "tester"))

    # Username length 20 (maximum) -> accepted
    def test_username_length_20(self):
        self.assertTrue(self.um.create_user("admin1", "a" * 20, "password1",
                                            "tester"))

    # Username length 21 (just above maximum) -> rejected
    def test_username_length_21(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", "a" * 21, "password1", "tester")

    # Password length 7 (just below minimum) -> rejected
    def test_password_length_7(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", "tester1", "a" * 7, "tester")

    # Password length 8 (minimum) -> accepted
    def test_password_length_8(self):
        self.assertTrue(self.um.create_user("admin1", "tester1", "a" * 8,
                                            "tester"))

    # Password length 9 (just above minimum) -> accepted
    def test_password_length_9(self):
        self.assertTrue(self.um.create_user("admin1", "tester1", "a" * 9,
                                            "tester"))


if __name__ == '__main__':
    unittest.main()
