# US32 - Change password
# White-box technique: Branch Coverage

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestChangePasswordBranchCoverage(unittest.TestCase):

    def setUp(self):
        old_hash = LoginSecurity.hash_password("Passw0rd")
        self.tan = User("tan", old_hash, "tester")
        self.sam = User("sam", old_hash, "developer")
        self.boss = User("boss", old_hash, "admin")
        self.users = {"tan": self.tan, "sam": self.sam, "boss": self.boss}

    def change(self, acting_user, target, current, new, confirm):
        return LoginSecurity.change_password(self.users, acting_user, target,
                                             current, new, confirm)

    # "not in users" True
    def test_not_in_users_true(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "ghost", "Passw0rd", "Newpass1", "Newpass1")

    # "not in users" False, "not active" True
    def test_not_active_true(self):
        self.tan.active = False
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # "not own and not admin" True
    def test_not_allowed_true(self):
        with self.assertRaises(ValueError):
            self.change(self.sam, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # "changing own" True, "current is None" True
    def test_current_none_true(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", None, "Newpass1", "Newpass1")

    # "current is None" False, "wrong current" True
    def test_wrong_current_true(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "wrong", "Newpass1", "Newpass1")

    # "length < 8" True
    def test_too_short_true(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Ab1", "Ab1")

    # "not has_upper" True
    def test_no_upper_true(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "newpass1", "newpass1")

    # "not has_digit" True
    def test_no_digit_true(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpassw", "Newpassw")

    # "passwords differ" True
    def test_not_matching_true(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass2")

    # "same as old" True
    def test_same_as_old_true(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Passw0rd", "Passw0rd")

    # Every check False, "not changing own" False (own change)
    def test_own_change(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    "Newpass1", "Newpass1"))

    # "changing own" False, "not changing own" True (admin reset)
    def test_admin_reset(self):
        self.assertTrue(self.change(self.boss, "tan", None,
                                    "Newpass1", "Newpass1"))


if __name__ == "__main__":
    unittest.main()
