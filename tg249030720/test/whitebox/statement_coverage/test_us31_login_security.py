# US31 - Log in securely
# White-box technique: Statement Coverage

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestLoginStatementCoverage(unittest.TestCase):

    def setUp(self):
        # one normal user called "tan" with the password "Passw0rd"
        password_hash = LoginSecurity.hash_password("Passw0rd")
        self.user = User("tan", password_hash, "tester")
        self.users = {"tan": self.user}

    # nothing entered error
    def test_nothing_entered(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, None, "x")

    # empty username error
    def test_empty_username(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "", "x")

    # unknown username error
    def test_unknown_username(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "sam", "x")

    # deactivated account error
    def test_deactivated_account(self):
        self.user.active = False
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # locked account error
    def test_locked_account(self):
        self.user.locked = True
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # third wrong password locks the account
    def test_third_wrong_password(self):
        self.user.failed_attempts = 2
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # second wrong password error
    def test_second_wrong_password(self):
        self.user.failed_attempts = 1
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # first wrong password error
    def test_first_wrong_password(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # correct login
    def test_correct_login(self):
        self.assertEqual(self.user,
                         LoginSecurity.login(self.users, "tan", "Passw0rd"))


if __name__ == "__main__":
    unittest.main()
