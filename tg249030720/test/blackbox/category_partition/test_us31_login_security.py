# US31 - Log in securely
# Black-box technique: Category Partition
# The categories and choices are in us31_login.txt.
# TSLGenerator made 10 test frames, so there is one test per frame.

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestLoginCategoryPartition(unittest.TestCase):

    def setUp(self):
        # one normal user called "tan" with the password "Passw0rd"
        password_hash = LoginSecurity.hash_password("Passw0rd")
        self.user = User("tan", password_hash, "tester")
        self.users = {"tan": self.user}

    # Test frame 1 <error>: Username = missing
    def test_frame_1(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, None, "Passw0rd")

    # Test frame 2 <error>: Username = empty or spaces
    def test_frame_2(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "  ", "Passw0rd")

    # Test frame 3 <error>: Username = unknown
    def test_frame_3(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "sam", "Passw0rd")

    # Test frame 4 <error>: Password = empty
    def test_frame_4(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "")

    # Test frame 5 <single>: Account state = deactivated
    def test_frame_5(self):
        self.user.active = False
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # Test frame 6 <single>: Account state = locked
    def test_frame_6(self):
        self.user.locked = True
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # Test frame 7: known, wrong, active, failed attempts before = none
    def test_frame_7(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")
        self.assertEqual(1, self.user.failed_attempts)

    # Test frame 8: known, wrong, active, failed attempts before = one
    def test_frame_8(self):
        self.user.failed_attempts = 1
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")
        self.assertEqual(2, self.user.failed_attempts)

    # Test frame 9: known, wrong, active, failed attempts before = two
    def test_frame_9(self):
        self.user.failed_attempts = 2
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")
        self.assertTrue(self.user.locked)

    # Test frame 10: known, correct, active
    def test_frame_10(self):
        self.assertEqual(self.user,
                         LoginSecurity.login(self.users, "tan", "Passw0rd"))


if __name__ == "__main__":
    unittest.main()
    