# US31 - Log in securely
# White-box technique: Condition Testing

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestLoginConditionTesting(unittest.TestCase):

    def setUp(self):
        # one normal user called "tan", password "Passw0rd"
        password_hash = LoginSecurity.hash_password("Passw0rd")
        self.user = User("tan", password_hash, "tester")
        self.users = {"tan": self.user}

    # "username is None" True ("password is None" not checked)
    def test_username_none(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, None, "Passw0rd")

    # "username is None" False, "password is None" True
    def test_password_none(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", None)

    # "username empty" True ("password empty" not checked)
    def test_username_empty(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, " ", "Passw0rd")

    # "username empty" False, "password empty" True
    def test_password_empty(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "")

    # None and empty checks all False: correct login
    def test_all_false_correct_login(self):
        self.assertEqual(self.user,
                         LoginSecurity.login(self.users, "tan", "Passw0rd"))

    # "username not in users" True
    def test_unknown_user(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "sam", "Passw0rd")

    # "not user.active" True
    def test_not_active(self):
        self.user.active = False
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # "user.locked" True
    def test_locked(self):
        self.user.locked = True
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # "wrong password" True and "attempts >= limit" True
    def test_wrong_reaches_limit(self):
        self.user.failed_attempts = 2
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # "attempts >= limit" False, "one attempt left" True
    def test_wrong_one_left(self):
        self.user.failed_attempts = 1
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # "one attempt left" False: first wrong attempt
    def test_wrong_first(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")


if __name__ == "__main__":
    unittest.main()
