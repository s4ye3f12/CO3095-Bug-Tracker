# US25 (Sprint 2, 5 points) - Keya
# As a tester, I want to reopen a resolved bug only within 14 days with a
# mandatory reason, and have it escalated after 3 reopens, so that recurring
# defects are tracked and flagged.


class ReopenManager:
    def __init__(self):
        self.reopen_counts = {}

    # Reopens a resolved bug. The user must be a tester, a reason must be
    # given, and it must be within 14 days of the bug being resolved.
    def reopen_bug(self, acting_user, bug_id, reason, days_since_resolved):
        pass

    # Returns True if the bug has been reopened 3 or more times.
    def should_escalate(self, bug_id):
        pass
