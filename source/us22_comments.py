# US22 (Sprint 1, 5 points) - Keya
# As a team member, I want to add comments to a bug with @mentions, a
# character limit and a 15-minute edit window so that discussion stays on
# the bug record and cannot be silently rewritten.


class CommentManager:
    def __init__(self):
        self.comments = {}

    # Adds a comment to a bug and returns its ID. Rejects empty comments,
    # comments over the character limit, unknown bugs and inactive users.
    def add_comment(self, bug_id, author, text):
        pass

    # Edits a comment. Only the author can edit it, and only within
    # 15 minutes of posting.
    def edit_comment(self, comment_id, editor, new_text, minutes_since_posted):
        pass

    # Returns a list of the valid @usernames mentioned in the text.
    def extract_mentions(self, text):
        pass
