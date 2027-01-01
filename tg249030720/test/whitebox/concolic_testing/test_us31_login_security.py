# US31 - Log in securely
# White-box technique: Concolic Testing

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestLoginConcolic(unittest.TestCase):

    def setUp(self):
        # one normal user called "tan", password "Passw0rd"
        password_hash = LoginSecurity.hash_password("Passw0rd")
        self.user = User("tan", password_hash, "tester")
        self.users = {"tan": self.user}

    # Run 1: starting input, correct login
    def test_run_1(self):
        self.assertEqual(self.user,
                         LoginSecurity.login(self.users, "tan", "Passw0rd"))

    # Run 2: flip "password correct" so wrong, first attempt
    def test_run_2(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # Run 3: flip "attempts + 1 == 2" so attempts before = 1
    def test_run_3(self):
        self.user.failed_attempts = 1
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # Run 4: flip "attempts + 1 >= 3" so attempts before = 2
    def test_run_4(self):
        self.user.failed_attempts = 2
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # Run 5: flip "not locked" sso locked
    def test_run_5(self):
        self.user.locked = True
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # Run 6: flip "active" so deactivated
    def test_run_6(self):
        self.user.active = False
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # Run 7: flip "user exists" so unknown username
    def test_run_7(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "sam", "Passw0rd")

    # Run 8: flip "not empty" so empty username
    def test_run_8(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "", "Passw0rd")

    # Run 9: flip "not None" so username is None
    def test_run_9(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, None, "Passw0rd")


if __name__ == "__main__":
    unittest.main()
