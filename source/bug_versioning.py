class BugVersioning:
    """User stories US45 and US48."""

    @staticmethod
    def manage_affected_version(project, bugs, user, action,
                                version, new_version=None):
        """US45 - Add, rename or archive a software version."""
        pass

    @staticmethod
    def resolve_edit_conflict(bug, user, original_values,
                              proposed_changes, resolutions=None):
        """US48 - Identify conflicting edits and apply resolutions."""
        pass