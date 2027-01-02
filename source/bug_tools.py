from source.constants import SEVERITIES, PRIORITIES

MANAGER_ROLES = ["project manager", "admin"]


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
        pass

    @staticmethod
    def merge_bugs(bugs, user, duplicate_id, original_id):
        """US39 - As a project manager, I want to merge duplicate bugs so
        that information isn't split across records."""
        if user is None or not user.active:
            raise ValueError("You must be logged in")
        if user.role not in MANAGER_ROLES:
            raise ValueError("Only project managers can merge bugs")
        if duplicate_id == original_id:
            raise ValueError("A bug can't be merged into itself")
        if duplicate_id not in bugs or original_id not in bugs:
            raise ValueError("Both bugs must exist")
        duplicate = bugs[duplicate_id]
        original = bugs[original_id]
        if duplicate.project != original.project:
            raise ValueError("Both bugs must be in the same project")
        if duplicate.status == "Closed" or original.status == "Closed":
            raise ValueError("Closed bugs can't be merged")

        # the original keeps the higher severity and priority
        new_severity = SEVERITIES.index(duplicate.severity)
        old_severity = SEVERITIES.index(original.severity)
        if new_severity > old_severity:
            original.severity = duplicate.severity
        new_priority = PRIORITIES.index(duplicate.priority)
        old_priority = PRIORITIES.index(original.priority)
        if new_priority > old_priority:
            original.priority = duplicate.priority

        for comment in duplicate.comments:
            original.comments.append(comment)
        for watcher in duplicate.watchers:
            if watcher not in original.watchers:
                original.watchers.append(watcher)

        duplicate.links.append(original_id)
        duplicate.status = "Closed"
        return original