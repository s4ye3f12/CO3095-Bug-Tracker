import re

from source.bug_workflow import VERSION_PATTERN
from source.models import now_text


class BugEvidence:
    """User stories US44 and US50."""

    @staticmethod
    def record_reproduction_attempt(bug, user, operating_system,
                                    version, reproduced, notes=""):
        """US50 - Record a bug reproduction attempt."""
        if user is None or not user.active or user.locked or user.role != "tester":
            raise ValueError("An active, unlocked tester account is required")
        if bug is None or bug.private:
            raise ValueError("Bug unavailable")
        if not isinstance(operating_system, str) or not operating_system.strip():
            raise ValueError("Operating system required")
        if not isinstance(version, str) or not re.fullmatch(VERSION_PATTERN, version):
            raise ValueError("Use a version such as 1.2 or 1.2.3")
        if not isinstance(reproduced, bool):
            raise ValueError("Reproduced must be True or False")
        if not isinstance(notes, str):
            raise ValueError("Notes must be text")
        attempt = {"os": operating_system.strip(), "version": version,
                   "reproduced": reproduced, "notes": notes.strip(),
                   "user": user.username, "time": now_text()}
        bug.reproduction_attempts.append(attempt)
        bug.history.append({"action": "Reproduction attempt recorded",
                            "user": user.username, "time": attempt["time"]})
        bug.revision += 1
        return attempt.copy()

    @staticmethod
    def reproduction_summary(bug, user):
        """US50 - Count successes and total attempts per OS and version."""
        if user is None or not user.active or user.locked:
            raise ValueError("An active, unlocked account is required")
        if user.role not in ("developer", "tester", "project manager", "admin"):
            raise ValueError("Role cannot view test evidence")
        if bug is None or bug.private:
            raise ValueError("Bug unavailable")
        counts = {}
        for attempt in bug.reproduction_attempts:
            key = (attempt["os"].casefold(), attempt["version"])
            group = counts.setdefault(key, {"attempts": 0, "reproduced": 0})
            group["attempts"] += 1
            if attempt["reproduced"]:
                group["reproduced"] += 1
        return counts

    @staticmethod
    def replace_attachment(bug, user, attachment_id,
                           new_attachment, reason):
        """US44 - Replace an attachment and retain earlier versions."""
        pass
