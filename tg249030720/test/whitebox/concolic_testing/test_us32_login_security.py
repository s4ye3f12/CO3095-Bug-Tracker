# US32 - Change password
# White-box technique: Concolic Testing

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestChangePasswordConcolic(unittest.TestCase):

    def setUp(self):
        old_hash = LoginSecurity.hash_password("Passw0rd")
        self.tan = User("tan", old_hash, "tester")
        self.sam = User("sam", old_hash, "developer")
        self.boss = User("boss", old_hash, "admin")
        self.users = {"tan": self.tan, "sam": self.sam, "boss": self.boss}

    def change(self, acting_user, target, current, new, confirm):
        return LoginSecurity.change_password(self.users, acting_user, target,
                                             current, new, confirm)

    # Run 1: starting input, own change that works
    def test_run_1(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    "Newpass1", "Newpass1"))

    # Run 2: flip "changing own", so an admin resets it
    def test_run_2(self):
        self.assertTrue(self.change(self.boss, "tan", None,
                                    "Newpass1", "Newpass1"))

    # Run 3: flip "new != old", so new is the same as old
    def test_run_3(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Passw0rd", "Passw0rd")

    # Run 4: flip "new == confirm", so they do not match
    def test_run_4(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass2")

    # Run 5: flip "has digit", so there is no digit
    def test_run_5(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpassw", "Newpassw")

    # Run 6: flip "has uppercase", so there is no uppercase
    def test_run_6(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "newpass1", "newpass1")

    # Run 7: flip "length >= 8", so it is too short
    def test_run_7(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Ab1", "Ab1")

    # Run 8: flip "current correct", so it is wrong
    def test_run_8(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "wrong", "Newpass1", "Newpass1")

    # Run 9: flip "current given", so it is None
    def test_run_9(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", None, "Newpass1", "Newpass1")

    # Run 10: flip "admin", so a non-admin changes someone else's
    def test_run_10(self):
        with self.assertRaises(ValueError):
            self.change(self.sam, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # Run 11: flip "active", so the account is deactivated
    def test_run_11(self):
        self.tan.active = False
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # Run 12: flip "in users", so the user does not exist
    def test_run_12(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "ghost", "Passw0rd", "Newpass1", "Newpass1")


if __name__ == "__main__":
    unittest.main()