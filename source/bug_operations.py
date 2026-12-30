import re

from source.models import now_text


class BugOperations:
    """User stories US05, US41 and US42."""

    @staticmethod
    def manage_bug_alias(bugs, user, bug_id, alias):
        """US42 - Assign or rename a unique bug alias."""
        if user is None or not user.active or user.locked:
            raise ValueError("An active, unlocked account is required")
        if user.role != "project manager":
            raise ValueError("Only a project manager can change aliases")
        if bug_id not in bugs or bugs[bug_id].private:
            raise ValueError("Bug unavailable")
        if not isinstance(alias, str):
            raise ValueError("Enter a text alias")
        alias = alias.strip()
        if not 3 <= len(alias) <= 30:
            raise ValueError("Use 3 to 30 characters")
        if not re.fullmatch(r"[A-Za-z0-9_-]+", alias):
            raise ValueError("Use letters, numbers, underscores or hyphens")
        if re.fullmatch(r"BUG-[0-9]+", alias, re.IGNORECASE):
            raise ValueError("Bug IDs are reserved")
        bug = bugs[bug_id]
        for other in bugs.values():
            if other.alias and other.alias.casefold() == alias.casefold():
                raise ValueError("Alias already in use")

        entry = {"action": "Alias assigned" if bug.alias is None else "Alias renamed",
                 "old": bug.alias, "new": alias, "user": user.username,
                 "time": now_text()}
        bug.alias = alias
        bug.history.append(entry)
        bug.revision += 1
        return bug

    @staticmethod
    def find_by_alias(bugs, user, alias):
        """US42 - Look up a public bug without exposing private reports."""
        if user is None or not user.active or user.locked:
            raise ValueError("An active, unlocked account is required")
        if not isinstance(alias, str) or not alias.strip():
            raise ValueError("Enter an alias")
        key = alias.strip().casefold()
        for bug in bugs.values():
            if not bug.private and bug.alias and bug.alias.casefold() == key:
                return bug
        raise ValueError("Bug unavailable")

    @staticmethod
    def bulk_edit_bugs(bugs, user, bug_ids, changes):
        """US05 - Apply validated changes to multiple bugs."""
        from source.constants import PRIORITIES, ROLES, SEVERITIES

        if user is None or not user.active or user.locked or user.role not in ROLES:
            raise ValueError("Active project account required")
        if not isinstance(bug_ids, (list, tuple)) or not bug_ids:
            raise ValueError("Select at least one bug")
        allowed = {"severity": SEVERITIES, "priority": PRIORITIES}
        if not isinstance(changes, dict) or not changes:
            raise ValueError("Select a change")
        for field, value in changes.items():
            if field not in allowed or value not in allowed[field]:
                raise ValueError("Invalid field or value")

        # Validate the entire batch before changing the first record.
        selected = {}
        for key in bug_ids:
            if not isinstance(key, str) or key not in bugs or bugs[key].private:
                raise ValueError("Bug unavailable")
            if key in selected:
                raise ValueError("Duplicate bug ID")
            selected[key] = bugs[key]
        if len({bug.project for bug in selected.values()}) != 1:
            raise ValueError("Select bugs from one project")
        updated = []
        for bug in selected.values():
            before = {k: getattr(bug, k) for k, v in changes.items() if getattr(bug, k) != v}
            if not before:
                continue
            for field in before:
                setattr(bug, field, changes[field])
            bug.history.append({"action": "Bulk edit", "old": before,
                                "new": dict(changes), "user": user.username, "time": now_text()})
            bug.revision += 1
            updated.append(bug.bug_id)
        return updated

    @staticmethod
    def clone_bug(bugs, user, bug_id, project, title,
                  selected_fields):
        """US41 - Create a new bug using selected existing details."""
        pass
