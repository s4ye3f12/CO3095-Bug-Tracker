# US32 - Change password
# Black-box technique: Equivalence Partitioning

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestChangePasswordEquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        old_hash = LoginSecurity.hash_password("Passw0rd")
        self.tan = User("tan", old_hash, "tester")
        self.sam = User("sam", old_hash, "developer")
        self.boss = User("boss", old_hash, "admin")
        self.users = {"tan": self.tan, "sam": self.sam, "boss": self.boss}

    def change(self, acting_user, target, current, new, confirm):
        return LoginSecurity.change_password(self.users, acting_user, target,
                                             current, new, confirm)

    # Valid: user changes their own password correctly
    def test_valid_own_change(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
         "Newpass1", "Newpass1"))

    # Valid: admin resets someone else's password
    def test_valid_admin_reset(self):
        self.assertTrue(self.change(self.boss, "tan", None,
         "Reset123", "Reset123"))

    # Invalid: user does not exist
    def test_unknown_user(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "ghost", "Passw0rd", "Newpass1", "Newpass1")

    # Invalid: not your own password and not an admin
    def test_not_allowed(self):
        with self.assertRaises(ValueError):
            self.change(self.sam, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # Invalid: current password is wrong
    def test_wrong_current(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "wrong", "Newpass1", "Newpass1")

    # Invalid: new password breaks the rules
    def test_weak_new_password(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "weak", "weak")

    # Invalid: new passwords do not match
    def test_not_matching(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass2")


if __name__ == "__main__":
    unittest.main()
