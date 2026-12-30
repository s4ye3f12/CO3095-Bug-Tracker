class BugCollaboration:
    """User stories US43, US47 and US49."""

    @staticmethod
    def manage_bug_vote(bugs, user, bug_id, action, allowance):
        """US49 - Cast or withdraw a vote within the project limit."""
        from source.constants import ROLES
        from source.models import now_text

        if user is None or not user.active or user.locked or user.role not in ROLES:
            raise ValueError("Active account required")
        bug = bugs.get(bug_id)
        if bug is None or bug.private or bug.status != "Open":
            raise ValueError("Open public bug required")
        if type(allowance) is not int or allowance < 0:
            raise ValueError("Invalid project allowance")
        if action == "cast":
            if user.username in bug.votes:
                raise ValueError("Already voted")
            used = sum(user.username in item.votes for item in bugs.values()
                       if item.project == bug.project and item.status == "Open")
            if used >= allowance:
                raise ValueError("Vote allowance exhausted")
            bug.votes.append(user.username)
        elif action == "withdraw":
            if user.username not in bug.votes:
                raise ValueError("No vote to withdraw")
            bug.votes.remove(user.username)
        else:
            raise ValueError("Choose cast or withdraw")
        bug.revision += 1
        bug.history.append({"action": "Vote " + action, "user": user.username, "time": now_text()})
        return len(bug.votes)

    @staticmethod
    def manage_patch_review(bug, user, patch_id, action,
                            reviewer=None, decision=None, notes=""):
        """US43 - Request a patch review or record a decision."""
        pass

    @staticmethod
    def manage_external_reference(bug, user, action, url):
        """US47 - Add or remove an external issue reference."""
        pass