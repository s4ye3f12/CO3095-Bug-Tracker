import hashlib

MAX_ATTEMPTS = 3
LOGIN_ERROR = "Wrong username or password"


class LoginSecurity:
    """User stories US31 and US32."""

    @staticmethod
    def hash_password(password):

        return hashlib.sha256(password.encode()).hexdigest()

    @staticmethod
    def login(users, username, password):
        """US31 - As a team member, I want to log in securely so that only
        authorised people can access bug records."""

        if username is None or password is None:
            raise ValueError("Please enter a username and password")
        username = username.strip().lower()
        if username == "" or password == "":
            raise ValueError("Please enter a username and password")

        # same message for a wrong username and a wrong password
        # so noone can work out which usernames exist
        if username not in users:
            raise ValueError(LOGIN_ERROR)
        user = users[username]

        if not user.active:
            raise ValueError("This account has been deactivated")
        if user.locked:
            raise ValueError("This account is locked, please contact an admin")


        if user.password_hash != LoginSecurity.hash_password(password):
            user.failed_attempts = user.failed_attempts + 1
            if user.failed_attempts >= MAX_ATTEMPTS:
                user.locked = True
                raise ValueError("Too many failed attempts, account locked")
            if user.failed_attempts == MAX_ATTEMPTS - 1:
                raise ValueError(LOGIN_ERROR + ", 1 attempt left")
            raise ValueError(LOGIN_ERROR)

        # correct password, so reset the counter
        user.failed_attempts = 0
        return user

    @staticmethod
    def change_password(users, acting_user, target_username,
                        current_password, new_password, confirm_password):
        """US32 - As a team member, I want to be able to change my password
        so that my account stays secure."""
        pass