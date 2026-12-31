import re

from source.bug_workflow import VERSION_PATTERN
from source.models import now_text


class BugVersioning:
    """User stories US45 and US48."""

    @staticmethod
    def manage_affected_version(project, bugs, user, action,
                                version, new_version=None):
        """US45 - Add, rename or archive a software version."""
        if user is None or not user.active or user.locked or user.role != "admin":
            raise ValueError("An active, unlocked admin account is required")
        if project is None:
            raise ValueError("Project required")
        if action not in ("add", "rename", "archive"):
            raise ValueError("Unknown version action")
        if action != "rename" and new_version is not None:
            raise ValueError("Only rename accepts a new version")
        if not isinstance(version, str) or not re.fullmatch(VERSION_PATTERN, version):
            raise ValueError("Use a version such as 1.2 or 1.2.3")
        known = project.versions + project.archived_versions
        if action == "add":
            if version in known:
                raise ValueError("Version already exists or is archived")
            project.versions.append(version)
        elif version not in project.versions:
            raise ValueError("Active version required")
        elif action == "archive":
            # Keep the original version label on historical reports.
            project.versions.remove(version)
            project.archived_versions.append(version)
        else:
            if not isinstance(new_version, str) or not re.fullmatch(VERSION_PATTERN, new_version):
                raise ValueError("Invalid new version")
            if new_version in known:
                raise ValueError("New version already exists or is archived")
            project.versions[project.versions.index(version)] = new_version
            for bug in bugs.values():
                if bug.project == project.name and bug.version == version:
                    bug.version = new_version
                    bug.revision += 1
                    bug.history.append({"action": "Version renamed", "old": version,
                                        "new": new_version, "user": user.username,
                                        "time": now_text()})
        return project

    @staticmethod
    def resolve_edit_conflict(bug, user, original_values,
                              proposed_changes, resolutions=None):
        """US48 - Identify conflicting edits and apply resolutions."""
        pass
