# US32 - Change password
# White-box technique: Loop Testing

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestChangePasswordLoopTesting(unittest.TestCase):

    def setUp(self):
        old_hash = LoginSecurity.hash_password("Passw0rd")
        self.tan = User("tan", old_hash, "tester")
        self.sam = User("sam", old_hash, "developer")
        self.boss = User("boss", old_hash, "admin")
        self.users = {"tan": self.tan, "sam": self.sam, "boss": self.boss}

    def change(self, acting_user, target, current, new, confirm):
        return LoginSecurity.change_password(self.users, acting_user, target,
                                             current, new, confirm)

    # 0 passes
    def test_zero_passes(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "", "")

    # 8 passes
    def test_eight_passes(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    "Abcdef12", "Abcdef12"))

    # 9 passes
    def test_nine_passes(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    "Abcdefg12", "Abcdefg12"))

    # 12 passes
    def test_typical_passes(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    "MyNewPass123", "MyNewPass123"))

    # 50 passes
    def test_many_passes(self):
        long_password = "A1" + "b" * 48
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    long_password, long_password))

    # Digit never found in any pass
    def test_digit_never_found(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Abcdefgh", "Abcdefgh")


if __name__ == "__main__":
    unittest.main()
