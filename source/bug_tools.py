MANAGER_ROLES = ["project manager", "admin"]


class BugTools:
    """User stories US35, US37, US38 and US39."""

    @staticmethod
    def set_private(bugs, user, bug_id, make_private, reason):
        """US35 - As a project manager, I want to label bugs as private so
        that sensitive issues aren't visible to everyone."""
        if user is None or not user.active:
            raise ValueError("You must be logged in")
        if user.role not in MANAGER_ROLES:
            raise ValueError("Only project managers can change bug privacy")
        if not isinstance(bug_id, int) or bug_id <= 0:
            raise ValueError("Bug ID must be a positive number")
        if bug_id not in bugs:
            raise ValueError("Bug not found")
        bug = bugs[bug_id]

        if bug.status == "Closed":
            raise ValueError("You can't change a closed bug")
        if bug.private == make_private:
            raise ValueError("The bug is already set like that")
        if make_private and len(reason.strip()) < 5:
            raise ValueError("Please give a reason of at least 5 characters")

        bug.history.append({"user": user.username, "field": "private",
                            "old": bug.private, "new": make_private})
        bug.private = make_private
        return bug

    @staticmethod
    def can_access_bug(bug, user, action):
        """US35 - Check if a user can view or comment on a bug."""
        if user is None or not user.active:
            return False
        if action != "view" and action != "comment":
            return False
        if not bug.private:
            return True
        # Only managers, the reporter and the assigned developer can access privae bugs
        if user.role in MANAGER_ROLES:
            return True
        if user.username == bug.reporter:
            return True
        if bug.assignee is not None and user.username == bug.assignee:
            return True
        return False

    @staticmethod
    def visible_bugs(bugs, user):
        """US35 - Hide private bugs from people who can't see them
        (used when searching)."""
        result = []
        for bug in bugs.values():
            if BugTools.can_access_bug(bug, user, "view"):
                result.append(bug)
        return result

    @staticmethod
    def manage_tag(bug, user, action, tag):
        """US37 - As a team member, I want to tag bugs so that I can group
        them in my own way."""
        pass

    @staticmethod
    def verify_bug(bug, user, result, notes):
        """US38 - As a tester, I want to verify a resolved bug before it's
        closed so that no fix goes unchecked."""
        pass

    @staticmethod
    def merge_bugs(bugs, user, duplicate_id, original_id):
        """US39 - As a project manager, I want to merge duplicate bugs so
        that information isn't split across records."""
        pass