import os
import re

from source.constants import PRIORITIES, SEVERITIES, STATUSES
from source.models import Bug, now_text

# Roles that are allowed to report a bug
SUBMIT_ROLES = ["tester", "developer", "project manager", "admin"]

MAX_TITLE_LENGTH = 100

# Versions look like 1.2 or 1.2.3
VERSION_PATTERN = r"[0-9]+\.[0-9]+(\.[0-9]+)?"

ALLOWED_ATTACHMENT_TYPES = [".png", ".jpg", ".jpeg", ".pdf", ".txt", ".log"]
MAX_ATTACHMENT_SIZE = 5 * 1024 * 1024  # 5 MB in bytes

# The statuses a bug can move to from each status
ALLOWED_TRANSITIONS = {
    "Open": ["In Progress"],
    "In Progress": ["Resolved"],
    "Resolved": ["Closed", "Reopened"],
    "Closed": ["Reopened"],
    "Reopened": ["In Progress"],
}

# Roles that are allowed to move a bug to each status
TRANSITION_ROLES = {
    "In Progress": ["developer", "project manager", "admin"],
    "Resolved": ["developer", "project manager", "admin"],
    "Closed": ["tester", "project manager", "admin"],
    "Reopened": ["tester", "project manager", "admin"],
}


class BugWorkflow:
    """User stories US11, US12, US13, US14, US15, US16, US17, US18, US20 and
    US36."""

    # Sprint 1

    @staticmethod
    def is_blank(text):
        # True if nothing was entered, or only spaces
        return text is None or text.strip() == ""

    @staticmethod
    def next_bug_id(bugs):
        # IDs are text (BUG-1, BUG-2...) so they stay the same in the JSON file
        number = len(bugs) + 1
        while "BUG-" + str(number) in bugs:
            number = number + 1
        return "BUG-" + str(number)

    @staticmethod
    def check_attachments(attachments):
        # each attachment is a dictionary with a "filename" and a "size"
        for attachment in attachments:
            filename = attachment["filename"]
            file_type = os.path.splitext(filename)[1].lower()
            if file_type not in ALLOWED_ATTACHMENT_TYPES:
                raise ValueError("Attachment type not allowed: " + filename)
            if attachment["size"] <= 0:
                raise ValueError("Attachment is empty: " + filename)
            if attachment["size"] > MAX_ATTACHMENT_SIZE:
                raise ValueError("Attachment is larger than 5 MB: " + filename)

    @staticmethod
    def submit_bug(bugs, user, project, title, description, severity,
                   priority, reproduction_steps, component="General",
                   version="", attachments=None):
        """US11 - As a tester, I want to submit a bug with title, description,
        severity, priority, version, reproduction steps and validated
        attachments so that developers receive complete, usable reports."""

        # the user must have a working account and a suitable role
        if user is None:
            raise ValueError("User not found")
        if not user.active:
            raise ValueError("This account has been deactivated")
        if user.locked:
            raise ValueError("This account is locked, please contact an admin")
        if user.role not in SUBMIT_ROLES:
            raise ValueError("Your role cannot submit bugs")

        if project is None:
            raise ValueError("Project not found")

        # required text
        if BugWorkflow.is_blank(title):
            raise ValueError("Title is required")
        title = title.strip()
        if len(title) > MAX_TITLE_LENGTH:
            raise ValueError("Title must be 100 characters or fewer")
        if BugWorkflow.is_blank(description):
            raise ValueError("Description is required")
        if BugWorkflow.is_blank(reproduction_steps):
            raise ValueError("Reproduction steps are required")

        # values that must come from a fixed list
        if severity not in SEVERITIES:
            raise ValueError("Severity is not valid")
        if priority not in PRIORITIES:
            raise ValueError("Priority is not valid")
        if component not in project.components:
            raise ValueError("Component not found in this project")

        # the version can be left empty, but if given it must look like one
        if version != "" and not re.fullmatch(VERSION_PATTERN, version):
            raise ValueError("Version must look like 1.2 or 1.2.3")

        if attachments is None:
            attachments = []
        BugWorkflow.check_attachments(attachments)

        # titles must be unique in a project (ignoring capital letters)
        for existing in bugs.values():
            if existing.project == project.name:
                if existing.title.lower() == title.lower():
                    raise ValueError("A bug with this title already exists")

        # everything is valid, so create and store the bug
        bug_id = BugWorkflow.next_bug_id(bugs)
        bug = Bug(bug_id, title, description.strip(), project.name,
                  user.username, severity, priority)
        bug.component = component
        bug.version = version
        bug.reproduction_steps = reproduction_steps.strip()
        bug.attachments = list(attachments)
        bug.history.append({"action": "Bug submitted",
                            "user": user.username,
                            "time": bug.created_at})
        bugs[bug_id] = bug
        return bug

    @staticmethod
    def transition_status(bug, user, new_status, resolution=None):
        """US12 - As a developer, I want bugs to move only through allowed
        status transitions (Open, In Progress, Resolved, Closed, Reopened)
        based on role so that nobody can skip workflow steps."""

        if bug is None:
            raise ValueError("Bug not found")

        # the user must have a working account
        if user is None:
            raise ValueError("User not found")
        if not user.active:
            raise ValueError("This account has been deactivated")
        if user.locked:
            raise ValueError("This account is locked, please contact an admin")

        # the new status must be real and be the next step in the workflow
        if new_status not in STATUSES:
            raise ValueError("Status is not valid")
        if new_status == bug.status:
            raise ValueError("Bug is already " + new_status)
        if new_status not in ALLOWED_TRANSITIONS[bug.status]:
            raise ValueError("Bug cannot move from " + bug.status + " to "
                             + new_status)
        if user.role not in TRANSITION_ROLES[new_status]:
            raise ValueError("Your role cannot move bugs to " + new_status)

        # extra information needed for some statuses
        if new_status == "In Progress" and BugWorkflow.is_blank(bug.assignee):
            raise ValueError("Bug must be assigned before it is started")
        if new_status == "Resolved" and BugWorkflow.is_blank(resolution):
            raise ValueError("Resolution is required")

        # everything is valid, so record the change and update the bug
        time = now_text()
        entry = {"action": "Status changed from " + bug.status + " to "
                           + new_status,
                 "user": user.username,
                 "time": time}
        if new_status == "Resolved":
            bug.resolved_at = time
            entry["resolution"] = resolution.strip()
        elif new_status == "Reopened":
            bug.resolved_at = None
        bug.history.append(entry)
        bug.status = new_status
        return bug

    @staticmethod
    def assign_bug(bug, user, users, bugs):
        """US13 - As a project manager, I want bugs assigned automatically
        based on priority, component and developer workload so that urgent bugs
        reach the right person quickly."""
        pass

    # Sprint 2

    @staticmethod
    def set_deadline(bug, user, deadline, reason):
        """US14 - As a project manager, I want each bug to have a
        priority-based resolution deadline and be flagged when near or past it
        so that overdue bugs do not go unnoticed."""
        pass

    @staticmethod
    def search_bugs(bugs, user, status=None, severity=None, assignee=None,
                    date_from=None, date_to=None, keyword=None):
        """US15 - As a developer, I want to search and filter bugs by status,
        severity, assignee, date range and keyword so that I can quickly find
        relevant bugs."""
        pass

    @staticmethod
    def link_bugs(bugs, user, bug_id, other_id, link_type):
        """US16 - As a tester, I want to link bugs as duplicates, blocking or
        related so that dependencies are visible and circular links are
        prevented."""
        pass

    @staticmethod
    def save_search_filter(saved_filters, user, name, filters):
        """US36 - As a developer, I want to save my search filters so that I
        can rerun common searches quickly."""
        pass

    # Sprint 3

    @staticmethod
    def manage_notifications(bug, user, event, preferences):
        """US17 - As a team member, I want notifications about bugs I am
        watching based on my preferences so that I do not have to keep checking
        for updates."""
        pass

    @staticmethod
    def apply_automation_rules(bug, rules, event, users):
        """US18 - As a project manager, I want to create if-then automation
        rules, such as escalating priority when a deadline is breached, so that
        routine actions happen without manual effort."""
        pass

    @staticmethod
    def generate_summary_report(bugs, user, date_from=None, date_to=None,
                                group_by="status"):
        """US20 - As a project manager, I want a summary report of bugs by
        severity and status with average resolution time so that I can judge
        quality trends over a chosen period."""
        pass
