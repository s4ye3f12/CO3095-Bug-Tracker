# US21 - Black-box testing: Equivalence Partitioning
# Tool: unittest (run with coverage)
# Each test picks one value from a valid or invalid partition of the inputs.
import unittest

from source.us21_user_accounts import UserManager


class TestUS21EquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.um = UserManager()
        self.um.create_user(None, "admin1", "password1", "admin")

    # Valid partition: valid username, password and role, created by an admin
    def test_valid_user(self):
        self.assertTrue(self.um.create_user("admin1", "dev1", "password1",
                                            "developer"))

    # Invalid partition: empty username
    def test_empty_username(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", "", "password1", "developer")

    # Invalid partition: username with symbols
    def test_username_with_symbols(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", "dev!1", "password1", "developer")

    # Invalid partition: username already taken
    def test_duplicate_username(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", "admin1", "password1", "developer")

    # Invalid partition: role not in ROLES
    def test_invalid_role(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", "dev1", "password1", "boss")

    # Invalid partition: acting user is not an admin
    def test_non_admin_creates_user(self):
        self.um.create_user("admin1", "dev1", "password1", "developer")
        with self.assertRaises(Exception):
            self.um.create_user("dev1", "dev2", "password1", "developer")

    # Valid partition: role allowed to do the action
    def test_permission_allowed(self):
        self.assertTrue(self.um.has_permission("admin1", "manage users"))

    # Invalid partition: role not allowed to do the action
    def test_permission_not_allowed(self):
        self.um.create_user("admin1", "tester1", "password1", "tester")
        self.assertFalse(self.um.has_permission("tester1", "manage users"))


if __name__ == '__main__':
    unittest.main()
