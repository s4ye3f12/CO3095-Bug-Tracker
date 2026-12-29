# US21 - White-box testing: Branch Coverage
# Tool: unittest + coverage (coverage run --branch)
# Each test makes one branch of create_user, update_user, deactivate_user,
# has_permission or is_active_admin go its true or false way.
import unittest

from source.us21_user_accounts import UserManager


class TestUS21BranchCoverage(unittest.TestCase):

    def setUp(self):
        self.um = UserManager()
        self.um.create_user(None, "admin1", "password1", "admin")
        self.um.create_user("admin1", "dev1", "password1", "developer")

    # create_user: every rejection branch
    def test_create_user_none_username(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", None, "password1", "tester")

    def test_create_user_short_username(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", "ab", "password1", "tester")

    def test_create_user_not_alnum(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", "a b c", "password1", "tester")

    def test_create_user_duplicate(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", "dev1", "password1", "tester")

    def test_create_user_bad_role(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", "new1", "password1", "boss")

    def test_create_user_none_password(self):
        with self.assertRaises(Exception):
            self.um.create_user("admin1", "new1", None, "tester")

    def test_first_user_not_admin(self):
        um = UserManager()
        with self.assertRaises(Exception):
            um.create_user(None, "first1", "password1", "tester")

    def test_create_user_by_non_admin(self):
        with self.assertRaises(Exception):
            self.um.create_user("dev1", "new1", "password1", "tester")

    def test_password_is_hashed(self):
        self.assertNotEqual("password1",
                            self.um.users["dev1"].password_hash)

    # is_active_admin: unknown user, inactive admin
    def test_is_active_admin_unknown(self):
        self.assertFalse(self.um.is_active_admin("ghost"))

    def test_is_active_admin_inactive(self):
        self.um.create_user("admin1", "admin2", "password1", "admin")
        self.um.deactivate_user("admin1", "admin2")
        self.assertFalse(self.um.is_active_admin("admin2"))

    # update_user
    def test_update_user_success(self):
        self.assertTrue(self.um.update_user("admin1", "dev1", "tester"))
        self.assertEqual("tester", self.um.users["dev1"].role)

    def test_update_user_not_admin(self):
        with self.assertRaises(Exception):
            self.um.update_user("dev1", "dev1", "admin")

    def test_update_user_unknown(self):
        with self.assertRaises(Exception):
            self.um.update_user("admin1", "ghost", "tester")

    def test_update_user_bad_role(self):
        with self.assertRaises(Exception):
            self.um.update_user("admin1", "dev1", "boss")

    def test_update_own_admin_role(self):
        with self.assertRaises(Exception):
            self.um.update_user("admin1", "admin1", "tester")

    def test_update_own_role_stays_admin(self):
        self.assertTrue(self.um.update_user("admin1", "admin1", "admin"))

    def test_update_deactivated_user(self):
        self.um.deactivate_user("admin1", "dev1")
        with self.assertRaises(Exception):
            self.um.update_user("admin1", "dev1", "tester")

    # deactivate_user
    def test_deactivate_success(self):
        self.assertTrue(self.um.deactivate_user("admin1", "dev1"))
        self.assertFalse(self.um.users["dev1"].active)

    def test_deactivate_not_admin(self):
        with self.assertRaises(Exception):
            self.um.deactivate_user("dev1", "admin1")

    def test_deactivate_unknown(self):
        with self.assertRaises(Exception):
            self.um.deactivate_user("admin1", "ghost")

    def test_deactivate_self(self):
        with self.assertRaises(Exception):
            self.um.deactivate_user("admin1", "admin1")

    def test_deactivate_twice(self):
        self.um.deactivate_user("admin1", "dev1")
        with self.assertRaises(Exception):
            self.um.deactivate_user("admin1", "dev1")

    # has_permission
    def test_permission_unknown_user(self):
        self.assertFalse(self.um.has_permission("ghost", "comment"))

    def test_permission_locked_user(self):
        self.um.users["dev1"].locked = True
        self.assertFalse(self.um.has_permission("dev1", "comment"))

    def test_permission_inactive_user(self):
        self.um.deactivate_user("admin1", "dev1")
        self.assertFalse(self.um.has_permission("dev1", "comment"))

    def test_permission_unknown_role(self):
        self.um.users["dev1"].role = "boss"
        self.assertFalse(self.um.has_permission("dev1", "comment"))

    def test_permission_allowed(self):
        self.assertTrue(self.um.has_permission("dev1", "edit bug"))


if __name__ == '__main__':
    unittest.main()
