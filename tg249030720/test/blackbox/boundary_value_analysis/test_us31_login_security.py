# US31 - Log in securely
# Black-box technique: Boundary Value Analysis
import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestLoginBoundaryValues(unittest.TestCase):

    def setUp(self):
        # one normal user called "tan" , password "Passw0rd"
        password_hash = LoginSecurity.hash_password("Passw0rd")
        self.user = User("tan", password_hash, "tester")
        self.users = {"tan": self.user}

    # Username boundary: empty string
    def test_empty_username(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "", "Passw0rd")

    # Username boundary: only spaces counts as empty
    def test_spaces_username(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "   ", "Passw0rd")

    # Password boundary: empty string
    def test_empty_password(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "")

    # Failed attempts boundary: 1st wrong attempt
    def test_first_failed_attempt(self):
        with self.assertRaises(ValueError) as error:
            LoginSecurity.login(self.users, "tan", "wrong")
        self.assertEqual("Wrong username or password", str(error.exception))

    # Failed attempts boundary: 2nd wrong attempt
    def test_second_failed_attempt(self):
        self.user.failed_attempts = 1
        with self.assertRaises(ValueError) as error:
            LoginSecurity.login(self.users, "tan", "wrong")
        self.assertEqual("Wrong username or password, 1 attempt left",
                         str(error.exception))

    # Failed attempts boundary: 3rd wrong attempt (locks)
    def test_third_failed_attempt(self):
        self.user.failed_attempts = 2
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")
        self.assertTrue(self.user.locked)

    # Just below the limit, then the right password resets the counter
    def test_correct_after_two_fails(self):
        self.user.failed_attempts = 2
        LoginSecurity.login(self.users, "tan", "Passw0rd")
        self.assertEqual(0, self.user.failed_attempts)


if __name__ == "__main__":
    unittest.main()
