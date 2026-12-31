# US21 (Sprint 1, 8 points) - Keya
# As an admin, I want to create, update and deactivate user accounts with a
# role (admin, project manager, developer, tester) so that only authorised
# users can perform each action on bugs.

import hashlib

from source.constants import ROLES
from source.models import User

# The actions each role is allowed to do.
PERMISSIONS = {
    "admin": ["manage users", "create bug", "edit bug", "assign bug",
              "close bug", "comment", "view reports"],
    "project manager": ["create bug", "edit bug", "assign bug", "close bug",
                        "comment", "view reports"],
    "developer": ["create bug", "edit bug", "comment"],
    "tester": ["create bug", "comment", "reopen bug"],
    "team member": ["create bug", "comment"],
}


class UserManager:
    def __init__(self):
        self.users = {}

    # Turns a plain password into a hash so it is never stored as plain text.
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    # Returns True if the user exists, is active and is an admin.
    def is_active_admin(self, username):
        user = self.users.get(username)
        if user is None:
            return False
        if not user.active:
            return False
        return user.role == "admin"

    # Creates a new user. The very first user must be an admin. After that,
    # only an active admin can create users. The username must be unique,
    # 3-20 letters or numbers, the role must be valid and the password must
    # be at least 8 characters.
    def create_user(self, acting_user, username, password, role):
        if username is None or username.strip() == "":
            raise Exception("Username cannot be empty")
        if len(username) < 3 or len(username) > 20:
            raise Exception("Username must be 3-20 characters")
        if not username.isalnum():
            raise Exception("Username can only contain letters and numbers")
        if username in self.users:
            raise Exception("Username already exists")
        if role not in ROLES:
            raise Exception("Invalid role")
        if password is None or len(password) < 8:
            raise Exception("Password must be at least 8 characters")
        if len(self.users) == 0:
            if role != "admin":
                raise Exception("The first user must be an admin")
        elif not self.is_active_admin(acting_user):
            raise Exception("Only an active admin can create users")

        self.users[username] = User(username, self.hash_password(password),
                                    role)
        return True

    # Changes a user's role. Only an active admin can do this, and an admin
    # cannot remove their own admin role.
    def update_user(self, acting_user, username, new_role):
        if not self.is_active_admin(acting_user):
            raise Exception("Only an active admin can update users")
        if username not in self.users:
            raise Exception("User does not exist")
        if new_role not in ROLES:
            raise Exception("Invalid role")
        if acting_user == username and new_role != "admin":
            raise Exception("You cannot remove your own admin role")
        user = self.users[username]
        if not user.active:
            raise Exception("Cannot update a deactivated user")
        user.role = new_role
        return True

    # Deactivates a user so they can no longer act on bugs. An admin cannot
    # deactivate themselves, so there is always at least one active admin.
    def deactivate_user(self, acting_user, username):
        if not self.is_active_admin(acting_user):
            raise Exception("Only an active admin can deactivate users")
        if username not in self.users:
            raise Exception("User does not exist")
        if acting_user == username:
            raise Exception("You cannot deactivate yourself")
        user = self.users[username]
        if not user.active:
            raise Exception("User is already deactivated")
        user.active = False
        return True

    # Returns True if the user's role is allowed to do the given action.
    def has_permission(self, username, action):
        user = self.users.get(username)
        if user is None:
            return False
        if not user.active or user.locked:
            return False
        if user.role not in PERMISSIONS:
            return False
        return action in PERMISSIONS[user.role]
