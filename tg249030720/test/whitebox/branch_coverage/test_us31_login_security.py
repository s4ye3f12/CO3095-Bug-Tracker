# US31 - Log in securely
# White-box technique: Branch Coverage

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestLoginBranchCoverage(unittest.TestCase):

    def setUp(self):
        # one normal user called "tan", password "Passw0rd"
        password_hash = LoginSecurity.hash_password("Passw0rd")
        self.user = User("tan", password_hash, "tester")
        self.users = {"tan": self.user}

    # "username or password is None" is True
    def test_none_true(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", None)

    # "is None" False, "username or password is empty" True
    def test_empty_true(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "")

    # "is empty" False, "username not in users" True
    def test_not_in_users_true(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "bob", "Passw0rd")

    # "not in users" False, "not user.active" true
    def test_not_active_true(self):
        self.user.active = False
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # "not user.active" False, "user.locked" True
    def test_locked_true(self):
        self.user.locked = True
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # "user.locked" False, "wrong password" True, "failed_attempts >= MAX_ATTEMPTS" True
    def test_reaches_limit_true(self):
        self.user.failed_attempts = 2
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # ">= MAX_ATTEMPTS" False, "failed_attempts == MAX_ATTEMPTS - 1" True
    def test_one_left_true(self):
        self.user.failed_attempts = 1
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # "failed_attempts == MAX_ATTEMPTS - 1" False
    def test_one_left_false(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # "wrong password" False: correct password
    def test_wrong_password_false(self):
        self.assertEqual(self.user,
                         LoginSecurity.login(self.users, "tan", "Passw0rd"))


if __name__ == "__main__":
    unittest.main()
