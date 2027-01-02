from source.models import Comment


class BugTools:
    """User stories US35, US37, US38 and US39."""

    @staticmethod
    def set_private(bugs, user, bug_id, make_private, reason):
        """US35 - As a project manager, I want to label bugs as private so
        that sensitive issues aren't visible to everyone."""
        pass

    @staticmethod
    def can_access_bug(bug, user, action):
        """US35 - Check if a user can view or comment on a bug."""
        pass

    @staticmethod
    def manage_tag(bug, user, action, tag):
        """US37 - As a team member, I want to tag bugs so that I can group
        them in my own way."""
        pass

    @staticmethod
    def verify_bug(bug, user, result, notes):
        """US38 - As a tester, I want to verify a resolved bug before it's
        closed so that no fix goes unchecked."""
        if user is None or not user.active:
            raise ValueError("You must be logged in")
        if user.role != "tester" and user.role != "admin":
            raise ValueError("Only testers can verify bugs")
        if user.username == bug.assignee:
            raise ValueError(
                "You can't verify your own fix" # testers can't check a fix they made themselves
            )
        if bug.status != "Resolved":
            raise ValueError("Only resolved bugs can be verified")
        if result != "pass" and result != "fail":
            raise ValueError("Result must be pass or fail")
        if len(notes.strip()) < 10:
            raise ValueError("Test notes must be at least 10 characters")

        comment = Comment(len(bug.comments) + 1, user.username, notes.strip())
        bug.comments.append(comment)

        if result == "pass":  # pass closes the bug, fail sends it back to the same developer
            bug.status = "Closed"
        else:
            bug.status = "In Progress"
        return bug.status

    @staticmethod
    def merge_bugs(bugs, user, duplicate_id, original_id):
        """US39 - As a project manager, I want to merge duplicate bugs so
        that information isn't split across records."""
        pass