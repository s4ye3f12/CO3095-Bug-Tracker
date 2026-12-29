# US21 (Sprint 1, 8 points) - Keya
# As an admin, I want to create, update and deactivate user accounts with a
# role (admin, project manager, developer, tester) so that only authorised
# users can perform each action on bugs.


class UserManager:
    def __init__(self):
        self.users = {}

    # Creates a new user. Only an admin can do this, the username must be
    # unique and the role must be one of the roles in constants.py.
    def create_user(self, acting_user, username, role):
        pass

    # Changes a user's name or role. Only an admin can do this.
    def update_user(self, acting_user, username, new_name, new_role):
        pass

    # Deactivates a user so they can no longer act on bugs. An admin cannot
    # deactivate themselves or the last active admin.
    def deactivate_user(self, acting_user, username):
        pass

    # Returns True if the user's role is allowed to do the given action.
    def has_permission(self, username, action):
        pass
