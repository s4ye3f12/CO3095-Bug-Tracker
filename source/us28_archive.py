# US28 (Sprint 3, 5 points) - Keya
# As an admin, I want closed bugs older than a set number of days to be
# archived to a separate file and restorable on request so that the active
# bug list stays fast and uncluttered.


class ArchiveManager:
    def __init__(self):
        self.archived_bugs = {}

    # Moves closed bugs older than the given number of days into the
    # archive. Returns how many bugs were archived.
    def archive_old_bugs(self, acting_user, bugs, older_than_days):
        pass

    # Moves an archived bug back into the active bug list.
    def restore_bug(self, acting_user, bug_id):
        pass
