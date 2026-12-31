# US32 - Change password
# White-box technique: Statement Coverage

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestChangePasswordStatementCoverage(unittest.TestCase):

    def setUp(self):
        old_hash = LoginSecurity.hash_password("Passw0rd")
        self.tan = User("tan", old_hash, "tester")
        self.sam = User("sam", old_hash, "developer")
        self.boss = User("boss", old_hash, "admin")
        self.users = {"tan": self.tan, "sam": self.sam, "boss": self.boss}

    def change(self, acting_user, target, current, new, confirm):
        return LoginSecurity.change_password(self.users, acting_user, target,
                                             current, new, confirm)

    # Runs the "User not found" error
    def test_user_not_found(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "ghost", "Passw0rd", "Newpass1", "Newpass1")

    # Runs the "deactivated" error
    def test_deactivated(self):
        self.tan.active = False
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # Runs the "only change your own password" error
    def test_not_own(self):
        with self.assertRaises(ValueError):
            self.change(self.sam, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # Runs the "enter your current password" error
    def test_current_missing(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", None, "Newpass1", "Newpass1")

    # Runs the "current password is wrong" error
    def test_current_wrong(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "wrong", "Newpass1", "Newpass1")

    # Runs the "at least 8 characters" error
    def test_too_short(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Ab1", "Ab1")

    # Runs the "needs an uppercase letter" error
    def test_no_uppercase(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "newpass1", "newpass1")

    # Runs the "needs a number" error
    def test_no_digit(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpassw", "Newpassw")

    # Runs the "do not match" error
    def test_not_matching(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass2")

    # Runs the "must be different" error
    def test_same_as_old(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Passw0rd", "Passw0rd")

    # Runs the admin reset (unlocks the account)
    def test_admin_reset(self):
        self.tan.locked = True
        self.assertTrue(self.change(self.boss, "tan", None,
                                    "Newpass1", "Newpass1"))
        self.assertFalse(self.tan.locked)


if __name__ == "__main__":
    unittest.main()
