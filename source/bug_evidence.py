class BugEvidence:
    """User stories US44 and US50."""

    @staticmethod
    def record_reproduction_attempt(bug, user, operating_system,
                                    version, reproduced, notes=""):
        """US50 - Record a bug reproduction attempt."""
        pass

    @staticmethod
    def replace_attachment(bug, user, attachment_id,
                           new_attachment, reason):
        """US44 - Replace an attachment and retain earlier versions."""
        pass