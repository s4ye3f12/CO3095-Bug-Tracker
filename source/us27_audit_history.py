# US27 (Sprint 3, 5 points) - Keya
# As a project manager, I want to view the full change history of a bug,
# filtered by field, user and date range, so that I can audit who changed
# what and when.


class AuditLog:
    def __init__(self):
        self.entries = []

    # Saves one change made to a bug.
    def record_change(self, bug_id, user, field, old_value, new_value,
                      change_date):
        pass

    # Returns the changes for a bug, filtered by field, user and date range.
    # Raises an exception if the start date is after the end date.
    def get_change_history(self, bug_id, field, user, start_date, end_date):
        pass
