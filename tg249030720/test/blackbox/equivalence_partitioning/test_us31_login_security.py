# US31 - Log in securely
# Black-box technique: Equivalence Partitioning

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestLoginEquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        # one normal user called "tan" with the password "Passw0rd"
        password_hash = LoginSecurity.hash_password("Passw0rd")
        self.user = User("tan", password_hash, "tester")
        self.users = {"tan": self.user}

    # Valid input: correct username and password
    def test_valid_login(self):
        self.assertEqual(self.user,
                         LoginSecurity.login(self.users, "tan", "Passw0rd"))

    # Invalid input: nothing entered
    def test_missing_input(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, None, None)

    # Invalid input: username that does not exist
    def test_unknown_user(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "sam", "Passw0rd")

    # Invalid input: wrong password
    def test_wrong_password(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # Invalid input: account has been deactivated
    def test_deactivated_account(self):
        self.user.active = False
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # Invalid input: account is locked
    def test_locked_account(self):
        self.user.locked = True
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")


if __name__ == "__main__":
    unittest.main()
    