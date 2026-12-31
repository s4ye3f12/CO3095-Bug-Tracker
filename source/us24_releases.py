# US24 (Sprint 2, 8 points) - Keya
# As a project manager, I want to assign bugs to a target release and be
# blocked from closing a release while critical or high bugs are still open
# so that releases do not ship with known serious defects.


class ReleaseManager:
    def __init__(self):
        self.releases = {}

    # Creates a new, open release.
    def create_release(self, acting_user, release_name):
        pass

    # Assigns a bug to a release. The release must exist and be open, and
    # the bug must not already be closed.
    def assign_bug_to_release(self, acting_user, bug_id, release_name):
        pass

    # Closes a release. Blocked if any critical or high severity bug in the
    # release is still open.
    def close_release(self, acting_user, release_name):
        pass
