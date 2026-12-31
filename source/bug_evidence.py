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
        import base64
        from copy import deepcopy
        from pathlib import PureWindowsPath
        from source.bug_workflow import BugWorkflow

        if user is None or not user.active or user.locked or user.role != "developer":
            raise ValueError("Active developer required")
        if bug is None or bug.private:
            raise ValueError("Bug unavailable")
        if not isinstance(attachment_id, str) or not attachment_id.strip():
            raise ValueError("Attachment ID required")
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError("Explain the replacement")
        if not isinstance(new_attachment, dict) or type(new_attachment.get("size")) is not int:
            raise ValueError("Attachment metadata and integer byte size required")
        name = new_attachment.get("filename")
        if not isinstance(name, str) or not name or PureWindowsPath(name).name != name:
            raise ValueError("Use a filename without a directory")
        BugWorkflow.check_attachments([new_attachment])
        # US11 records can lack IDs. Keep the original filename as a stable key.
        matches = [i for i, item in enumerate(bug.attachments)
                   if item.get("id", item["filename"]) == attachment_id]
        if len(matches) != 1:
            raise ValueError("Missing or ambiguous attachment")
        index = matches[0]
        old = bug.attachments[index]
        new = {"id": attachment_id, "filename": name, "size": new_attachment["size"]}
        # US11 may supply metadata only. Never silently drop a stored payload.
        if "content_b64" in new_attachment:
            data = new_attachment["content_b64"]
            if not isinstance(data, str) or len(data) > 4 * ((new["size"] + 2) // 3):
                raise ValueError("Invalid encoded attachment size")
            if len(base64.b64decode(data, validate=True)) != new["size"]:
                raise ValueError("File size does not match the supplied content")
            new["content_b64"] = data
        elif "content_b64" in old:
            raise ValueError("Supply content for this replacement")
        stamp = now_text()
        versions = bug.attachment_versions.setdefault(attachment_id, [])
        versions.append({"previous": deepcopy(old), "reason": reason.strip(),
                         "user": user.username, "time": stamp})
        bug.attachments[index] = new
        bug.revision += 1
        bug.history.append({"action": "Attachment replaced", "id": attachment_id,
                            "version": len(versions) + 1, "user": user.username, "time": stamp})
        return new.copy()
