# US32 - Change password
# Black-box technique: Category Partition

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestChangePasswordCategoryPartition(unittest.TestCase):

    def setUp(self):
        old_hash = LoginSecurity.hash_password("Passw0rd")
        self.tan = User("tan", old_hash, "tester")
        self.sam = User("sam", old_hash, "developer")
        self.boss = User("boss", old_hash, "admin")
        self.users = {"tan": self.tan, "sam": self.sam, "boss": self.boss}

    def change(self, acting_user, target, current, new, confirm):
        return LoginSecurity.change_password(self.users, acting_user, target,
                                             current, new, confirm)

    # Test frame 1 <error>, target user = unknown
    def test_frame_1(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "ghost", "Passw0rd", "Newpass1", "Newpass1")

    # Test frame 2 <error>, target user = deactivated
    def test_frame_2(self):
        self.tan.active = False
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # Test frame 3 <error>, Who is changing it = someone else
    def test_frame_3(self):
        with self.assertRaises(ValueError):
            self.change(self.sam, "tan", "Passw0rd", "Newpass1", "Newpass1")

    # Test frame 4 <error>, Current password = missing
    def test_frame_4(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", None, "Newpass1", "Newpass1")

    # Test frame 5 <error>, current password = wrong
    def test_frame_5(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "wrong", "Newpass1", "Newpass1")

    # Test frame 6 <error>, New password = too short
    def test_frame_6(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Ab1", "Ab1")

    # Test frame 7 <error>, New password = no uppercase
    def test_frame_7(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "newpass1", "newpass1")

    # Test frame 8 <error>, New password = no digit
    def test_frame_8(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpassw", "Newpassw")

    # Test frame 9 <error>, New password = same as old
    def test_frame_9(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Passw0rd", "Passw0rd")

    # Test frame 10 <error>, Confirm password = does not match
    def test_frame_10(self):
        with self.assertRaises(ValueError):
            self.change(self.tan, "tan", "Passw0rd", "Newpass1", "Newpass2")

    # Test frame 11: Choices - active, the user themselves, correct, valid, matches
    def test_frame_11(self):
        self.assertTrue(self.change(self.tan, "tan", "Passw0rd",
                                    "Newpass1", "Newpass1"))

    # Test frame 12: Choices - active, an admin, valid, matches
    def test_frame_12(self):
        self.assertTrue(self.change(self.boss, "tan", None,
                                    "Newpass1", "Newpass1"))


if __name__ == "__main__":
    unittest.main()
