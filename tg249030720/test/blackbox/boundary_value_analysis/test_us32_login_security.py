# US32 - Change password
# Black-box technique: Boundary Value Analysis

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestChangePasswordBoundaryValues(unittest.TestCase):

    def setUp(self):
        old_hash = LoginSecurity.hash_password("Passw0rd")
        self.tan = User("tan", old_hash, "tester")
        self.sam = User("sam", old_hash, "developer")
        self.boss = User("boss", old_hash, "admin")
        self.users = {"tan": self.tan, "sam": self.sam, "boss": self.boss}

    def change(self, acting_user, target, current, new, confirm):
        return LoginSecurity.change_password(self.users, acting_user, target,
                                             current, new, confirm)

    # Length 7
    def test_length_7(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Abcde12", "Abcde12")

    # Length 8: exactly the minimum
    def test_length_8(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    "Abcdef12", "Abcdef12"))

    # Length 9
    def test_length_9(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    "Abcdefg12", "Abcdefg12"))

    # 0 uppercase letters
    def test_no_uppercase(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "abcdefg1", "abcdefg1")

    # Exactly 1 uppercase letter
    def test_one_uppercase(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    "abcdefG1", "abcdefG1"))

    # 0 digits
    def test_no_digit(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Abcdefgh", "Abcdefgh")

    # Exactly 1 digit
    def test_one_digit(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    "Abcdefg1", "Abcdefg1"))

    # New password the same as the old one
    def test_same_as_old(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Passw0rd", "Passw0rd")


if __name__ == "__main__":
    unittest.main()