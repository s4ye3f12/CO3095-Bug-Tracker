# US22 (Sprint 1, 5 points) - Keya
# As a team member, I want to add comments to a bug with @mentions, a
# character limit and a 15-minute edit window so that discussion stays on
# the bug record and cannot be silently rewritten.

from source.models import Comment

MAX_LENGTH = 500
EDIT_WINDOW_MINUTES = 15


class CommentManager:
    # users is a dictionary of username -> User (e.g. UserManager().users)
    def __init__(self, users):
        self.users = users

    # Adds a comment to a bug and returns it. Rejects closed bugs, unknown or
    # inactive users, empty comments and comments over the character limit.
    # Only the reporter, the assignee, admins and project managers can
    # comment on a private bug. Anyone @mentioned is added as a watcher.
    def add_comment(self, bug, author, text):
        if bug is None:
            raise Exception("Bug does not exist")
        if bug.status == "Closed":
            raise Exception("Cannot comment on a closed bug")
        if author not in self.users:
            raise Exception("User does not exist")
        user = self.users[author]
        if not user.active:
            raise Exception("User is deactivated")
        if text is None or text.strip() == "":
            raise Exception("Comment cannot be empty")
        if len(text) > MAX_LENGTH:
            raise Exception("Comment is over the character limit")
        if bug.private:
            allowed = (author == bug.reporter or author == bug.assignee
                       or user.role in ["admin", "project manager"])
            if not allowed:
                raise Exception("You cannot comment on this private bug")

        comment_id = str(bug.bug_id) + "-C" + str(len(bug.comments) + 1)
        comment = Comment(comment_id, author, text.strip())
        bug.comments.append(comment)
        for name in self.extract_mentions(text):
            if name not in bug.watchers:
                bug.watchers.append(name)
        return comment

    # Edits a comment. Only the author can edit it, and only within
    # 15 minutes of posting. The new text follows the same rules as a new
    # comment.
    def edit_comment(self, bug, comment_id, editor, new_text,
                     minutes_since_posted):
        comment = None
        for c in bug.comments:
            if c.comment_id == comment_id:
                comment = c
        if comment is None:
            raise Exception("Comment does not exist")
        if editor != comment.author:
            raise Exception("Only the author can edit this comment")
        if minutes_since_posted < 0:
            raise Exception("Invalid time")
        if minutes_since_posted > EDIT_WINDOW_MINUTES:
            raise Exception("The 15-minute edit window has passed")
        if new_text is None or new_text.strip() == "":
            raise Exception("Comment cannot be empty")
        if len(new_text) > MAX_LENGTH:
            raise Exception("Comment is over the character limit")
        comment.text = new_text.strip()
        comment.edited = True
        return True

    # Returns a list of the valid @usernames mentioned in the text, with no
    # duplicates and without inactive users.
    def extract_mentions(self, text):
        mentions = []
        for word in text.split():
            if word.startswith("@") and len(word) > 1:
                name = word[1:].strip(".,!?:;")
                if name in self.users and self.users[name].active:
                    if name not in mentions:
                        mentions.append(name)
        return mentions
