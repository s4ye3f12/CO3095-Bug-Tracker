class BugCollaboration:
    """User stories US43, US47 and US49."""

    @staticmethod
    def manage_bug_vote(bugs, user, bug_id, action, allowance):
        """US49 - Cast or withdraw a vote within the project limit."""
        pass

    @staticmethod
    def manage_patch_review(bug, user, patch_id, action,
                            reviewer=None, decision=None, notes=""):
        """US43 - Request a patch review or record a decision."""
        pass

    @staticmethod
    def manage_external_reference(bug, user, action, url):
        """US47 - Add or remove an external issue reference."""
        pass