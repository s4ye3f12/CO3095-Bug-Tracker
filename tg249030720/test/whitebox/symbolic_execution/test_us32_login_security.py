# US32 - Change password
# White-box technique: Symbolic Execution

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestChangePasswordSymbolic(unittest.TestCase):

    def setUp(self):
        old_hash = LoginSecurity.hash_password("Passw0rd")
        self.tan = User("tan", old_hash, "tester")
        self.sam = User("sam", old_hash, "developer")
        self.boss = User("boss", old_hash, "admin")
        self.users = {"tan": self.tan, "sam": self.sam, "boss": self.boss}

    def change(self, acting_user, target, current, new, confirm):
        return LoginSecurity.change_password(self.users, acting_user, target,
                                             current, new, confirm)

    # Path 1: target not in users
    def test_path_1(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "ghost", "Passw0rd", "Newpass1", "Newpass1")

    # Path 2: in users AND not active
    def test_path_2(self):
        self.tan.active = False
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # Path 3: active AND not own AND not admin
    def test_path_3(self):
        with self.assertRaises(ValueError):
            self.change(self.sam, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # Path 4: own AND current is None
    def test_path_4(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", None, "Newpass1", "Newpass1")

    # Path 5: own AND current given AND current wrong
    def test_path_5(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "wrong", "Newpass1", "Newpass1")

    # Path 6: allowed AND length < 8
    def test_path_6(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Ab1", "Ab1")

    # Path 7: length >= 8 AND no uppercase
    def test_path_7(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "newpass1", "newpass1")

    # Path 8: uppercase AND no digit
    def test_path_8(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpassw", "Newpassw")

    # Path 9: rules met AND new != confirm
    def test_path_9(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass2")

    # Path 10: new == confirm AND new == old
    def test_path_10(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Passw0rd", "Passw0rd")

    # Path 11: new != old AND own change
    def test_path_11(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    "Newpass1", "Newpass1"))

    # Path 12: new != old AND admin reset
    def test_path_12(self):
        self.assertTrue(self.change(self.boss, "tan", None,
                                    "Newpass1", "Newpass1"))


if __name__ == "__main__":
    unittest.main()
