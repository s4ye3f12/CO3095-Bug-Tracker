# US32 - Change password
# White-box technique: Condition Testing

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestChangePasswordConditionTesting(unittest.TestCase):

    def setUp(self):
        old_hash = LoginSecurity.hash_password("Passw0rd")
        self.tan = User("tan", old_hash, "tester")
        self.sam = User("sam", old_hash, "developer")
        self.boss = User("boss", old_hash, "admin")
        self.users = {"tan": self.tan, "sam": self.sam, "boss": self.boss}

    def change(self, acting_user, target, current, new, confirm):
        return LoginSecurity.change_password(self.users, acting_user, target,
                                             current, new, confirm)

    # "not changing own" True, "role is not admin" True
    def test_not_own_not_admin(self):
        with self.assertRaises(ValueError):
            self.change(self.sam, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # "not changing own" True, "role is not admin" False
    def test_not_own_admin(self):
        self.assertTrue(self.change(self.boss, "tan", None,
                                    "Newpass1", "Newpass1"))

    # "not changing own" False
    def test_own(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    "Newpass1", "Newpass1"))

    # "user not in users" True
    def test_unknown_user(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "ghost", "Passw0rd", "Newpass1", "Newpass1")

    # "not active" True
    def test_not_active(self):
        self.tan.active = False
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # "current is None" True
    def test_current_none(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", None, "Newpass1", "Newpass1")

    # "wrong current" True
    def test_wrong_current(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "wrong", "Newpass1", "Newpass1")

    # "length < 8" True
    def test_too_short(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Ab1", "Ab1")

    # "has_upper" False
    def test_no_upper(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "newpass1", "newpass1")

    # "has_digit" False
    def test_no_digit(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpassw", "Newpassw")

    # "passwords differ" True
    def test_not_matching(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass2")

    # "same as old" True
    def test_same_as_old(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Passw0rd", "Passw0rd")


if __name__ == "__main__":
    unittest.main()
