# US31 - Log in securely
# White-box technique: Symbolic Execution

import unittest

from source.login_security import LoginSecurity
from source.models import User


class TestLoginSymbolic(unittest.TestCase):

    def setUp(self):
        # one normal user called "tan" with the password "Passw0rd"
        password_hash = LoginSecurity.hash_password("Passw0rd")
        self.user = User("tan", password_hash, "tester")
        self.users = {"tan": self.user}

    # Path 1: username or password is None
    def test_path_1(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, None, None)

    # Path 2: not None AND (username or password empty)
    def test_path_2(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "")

    # Path 3: not empty AND username not in users
    def test_path_3(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "sam", "Passw0rd")

    # Path 4: user exists AND not active
    def test_path_4(self):
        self.user.active = False
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # Path 5: active AND locked
    def test_path_5(self):
        self.user.locked = True
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "Passw0rd")

    # Path 6: not locked AND wrong password AND attempts + 1 >= 3
    def test_path_6(self):
        self.user.failed_attempts = 2
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # Path 7: wrong password AND attempts + 1 == 2
    def test_path_7(self):
        self.user.failed_attempts = 1
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # Path 8: wrong password AND attempts + 1 < 2
    def test_path_8(self):
        with self.assertRaises(ValueError):
            LoginSecurity.login(self.users, "tan", "wrong")

    # Path 9: not locked AND correct password
    def test_path_9(self):
        self.assertEqual(self.user,
                         LoginSecurity.login(self.users, "tan", "Passw0rd"))


if __name__ == "__main__":
    unittest.main()
