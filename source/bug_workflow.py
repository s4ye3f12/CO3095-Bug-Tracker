import copy
import os
import re
from datetime import datetime, timedelta

from source.constants import PRIORITIES, ROLES, SEVERITIES, STATUSES
from source.models import Bug, Comment, now_text
from source.us22_comments import MAX_LENGTH as MAX_COMMENT_LENGTH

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

# Roles that are allowed to run the automatic assignment
ASSIGN_ROLES = ["project manager", "admin"]

# Finished bugs cannot be assigned and do not count towards workload
FINISHED_STATUSES = ["Resolved", "Closed"]

# Bugs with these priorities can be assigned even if every developer is full
HIGH_PRIORITIES = ["high", "urgent"]

# The most unfinished bugs a developer should have at once
MAX_WORKLOAD = 5

# Roles that are allowed to set a deadline
DEADLINE_ROLES = ["project manager", "admin"]

# How many days each priority gets before the bug should be resolved
DEADLINE_DAYS = {"urgent": 1, "high": 3, "medium": 7, "low": 14}

# Roles that are allowed to see every private bug
PRIVATE_ROLES = ["project manager", "admin"]

# Roles that are allowed to link bugs
LINK_ROLES = ["tester", "developer", "project manager", "admin"]

LINK_TYPES = ["duplicate", "blocks", "related"]

# The link saved on the other bug, a duplicate only points one way
REVERSE_LINKS = {"blocks": "blocked_by", "related": "related"}

# The history text for the first bug and then the other bug
LINK_ACTIONS = {
    "duplicate": ("Marked as a duplicate of ", "Marked as the original of "),
    "blocks": ("Linked as blocking ", "Linked as blocked by "),
    "related": ("Linked as related to ", "Linked as related to "),
}

# The filters from search_bugs that can be saved
FILTER_KEYS = ["status", "severity", "assignee", "date_from", "date_to",
               "keyword"]

MAX_FILTER_NAME_LENGTH = 50

# Filter names can have letters, digits, spaces, underscores and hyphens
FILTER_NAME_PATTERN = r"[A-Za-z0-9 _-]+"

# The most filters each user can save
MAX_SAVED_FILTERS = 20

# The events that can create a notification and the text for each one
EVENT_MESSAGES = {
    "created": "was created",
    "status_changed": "has a new status",
    "assigned": "was assigned",
    "comment_added": "has a new comment",
    "priority_changed": "has a new priority",
    "deadline_overdue": "is past its deadline",
    "resolved": "was resolved",
}
NOTIFICATION_EVENTS = list(EVENT_MESSAGES)

# These events always notify for serious bugs, unless everything is muted
IMPORTANT_EVENTS = ["deadline_overdue", "assigned"]
SERIOUS_SEVERITIES = ["high", "critical"]

# Used for any preference a watcher has not set
DEFAULT_PREFERENCES = {
    "mute_all": False,
    "events": NOTIFICATION_EVENTS,
    "min_severity": "low",
    "muted_bugs": [],
}

# Roles that are allowed to create automation rules
RULE_ROLES = ["project manager", "admin"]

# The allowed values for each condition field, None means any text
CONDITION_FIELDS = {
    "priority": PRIORITIES,
    "severity": SEVERITIES,
    "status": STATUSES,
    "component": None,
    "assignee": None,
}

# These compare with one value, the list operators need a list of values
SINGLE_OPERATORS = ["==", "!="]
LIST_OPERATORS = ["in", "not in"]

# The assignee value to use in a condition when nobody has the bug
UNASSIGNED = "unassigned"

ACTION_TYPES = ["set_priority", "assign_to", "add_tag", "add_comment",
                "notify"]

# The set_priority value that moves up one level instead of to a set priority
ESCALATE = "escalate"

NOTIFY_TARGETS = ["reporter", "assignee", "watchers"]

# Actions that cause another event, which can then set off more rules
ACTION_EVENTS = {
    "set_priority": "priority_changed",
    "assign_to": "assigned",
    "add_comment": "comment_added",
}

# The most rules that can run from one event, including any chained rules
MAX_RULES_PER_EVENT = 10

# The name saved in the history and on comments made by a rule
AUTOMATION_USER = "automation"

# Roles that are allowed to see the summary report
REPORT_ROLES = ["project manager", "admin"]

# What each group_by choice puts in the report
REPORT_GROUPS = {
    "severity": ["severity"],
    "status": ["status"],
    "both": ["severity", "status"],
}

# Every value is listed so groups without any bugs are still shown
GROUP_VALUES = {"severity": SEVERITIES, "status": STATUSES}


class BugWorkflow:
    """User stories US11, US12, US13, US14, US15, US16, US17, US18, US20 and
    US36."""

    # Sprint 1

    # I made this so I don't repeat the same empty check for every field
    @staticmethod
    def is_blank(text):
        # True if nothing was entered, or only spaces
        return text is None or text.strip() == ""

    @staticmethod
    def next_bug_id(bugs):
        # IDs are text (BUG-1, BUG-2 etc) so they stay the same in the JSON
        # file, this keeps counting up until it finds an ID that isn't taken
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
            # this clears the old date because the bug isn't fixed anymore
            bug.resolved_at = None
        bug.history.append(entry)
        bug.status = new_status
        return bug

    @staticmethod
    def find_candidates(users, component, developer_components):
        # working developers, only those on the component if there are any
        eligible = []
        for person in users.values():
            if (person.active and not person.locked
                    and person.role == "developer"):
                eligible.append(person.username)

        matching = []
        for username in eligible:
            if component in developer_components.get(username, []):
                matching.append(username)
        if matching:
            return matching
        return eligible

    @staticmethod
    def count_workload(username, bug, bugs):
        # counts their other unfinished bugs and how many are high priority
        workload = 0
        high_priority = 0
        for other in bugs.values():
            if other.bug_id == bug.bug_id or other.assignee != username:
                continue
            if other.status in FINISHED_STATUSES:
                continue
            workload = workload + 1
            if other.priority in HIGH_PRIORITIES:
                high_priority = high_priority + 1
        return workload, high_priority

    @staticmethod
    def assign_bug(bug, user, users, bugs, developer_components=None):
        """US13 - As a project manager, I want bugs assigned automatically
        based on priority, component and developer workload so that urgent bugs
        reach the right person quickly."""

        if bug is None:
            raise ValueError("Bug not found")

        # the user must have a working account and a suitable role
        if user is None:
            raise ValueError("User not found")
        if not user.active:
            raise ValueError("This account has been deactivated")
        if user.locked:
            raise ValueError("This account is locked, please contact an admin")
        if user.role not in ASSIGN_ROLES:
            raise ValueError("Your role cannot assign bugs")

        if bug.status in FINISHED_STATUSES:
            raise ValueError("Bug cannot be assigned when it is " + bug.status)
        if not users:
            raise ValueError("There are no users to assign the bug to")

        # developer_components is a dictionary of username to component names
        if developer_components is None:
            developer_components = {}
        candidates = BugWorkflow.find_candidates(users, bug.component,
                                                 developer_components)
        if not candidates:
            raise ValueError("No developer is available for this bug")

        # lowest workload first, then fewest high priority bugs, then A to Z
        ranking = []
        for username in candidates:
            workload, high_priority = BugWorkflow.count_workload(
                username, bug, bugs)
            ranking.append((workload, high_priority, username.lower(),
                            username))
        best = min(ranking)
        # nobody gets overloaded, but high and urgent bugs still go through
        if best[0] >= MAX_WORKLOAD and bug.priority not in HIGH_PRIORITIES:
            raise ValueError("Every suitable developer is at the maximum "
                             "workload")

        # everything is valid, so record the change and update the bug
        assignee = best[3]
        bug.history.append({"action": "Assigned to " + assignee,
                            "user": user.username,
                            "time": now_text()})
        bug.assignee = assignee
        return bug

    # Sprint 2

    @staticmethod
    def read_date(text, name):
        # a date without a time means the end of that day
        try:
            if len(text) == 10:
                text = text + "T23:59:59"
            return datetime.strptime(text, "%Y-%m-%dT%H:%M:%S")
        except (TypeError, ValueError):
            raise ValueError(name + " is not a valid date")

    @staticmethod
    def default_deadline(bug):
        # None if the bug's priority does not have a default
        if bug.priority not in DEADLINE_DAYS:
            return None
        created = BugWorkflow.read_date(bug.created_at, "Created date")
        return created + timedelta(days=DEADLINE_DAYS[bug.priority])

    # I made this so every bug has a deadline even if nobody has set one
    @staticmethod
    def get_deadline(bug):
        deadline = getattr(bug, "deadline", None)
        if deadline is None:
            return BugWorkflow.default_deadline(bug)
        return BugWorkflow.read_date(deadline, "Deadline")

    @staticmethod
    def set_deadline(bug, user, deadline, reason):
        """US14 - As a project manager, I want each bug to have a
        priority-based resolution deadline and be flagged when near or past it
        so that overdue bugs do not go unnoticed."""

        if bug is None:
            raise ValueError("Bug not found")

        # the user must have a working account and a suitable role
        if user is None:
            raise ValueError("User not found")
        if not user.active:
            raise ValueError("This account has been deactivated")
        if user.locked:
            raise ValueError("This account is locked, please contact an admin")
        if user.role not in DEADLINE_ROLES:
            raise ValueError("Your role cannot set deadlines")

        if bug.status in FINISHED_STATUSES:
            raise ValueError("Deadline cannot be set when the bug is "
                             + bug.status)

        # leaving the deadline as None goes back to the default
        default = BugWorkflow.default_deadline(bug)
        if deadline is None:
            new_deadline = default
        else:
            new_deadline = BugWorkflow.read_date(deadline, "Deadline")
        if new_deadline is None:
            raise ValueError("There is no default deadline for this priority")

        time = now_text()
        if new_deadline < BugWorkflow.read_date(time, "Current date"):
            raise ValueError("Deadline cannot be in the past")
        if new_deadline != default and BugWorkflow.is_blank(reason):
            raise ValueError("Reason is required to change the default "
                             "deadline")

        # everything is valid, so record the change and update the bug
        deadline_text = new_deadline.isoformat(timespec="seconds")
        entry = {"action": "Deadline set to " + deadline_text,
                 "user": user.username,
                 "time": time}
        if not BugWorkflow.is_blank(reason):
            entry["reason"] = reason.strip()
        bug.history.append(entry)
        bug.deadline = deadline_text
        return bug

    @staticmethod
    def check_deadline_status(bug, now, warning_ratio):
        """US14 - Return "No deadline", "On track", "Due soon", "Overdue" or
        "Completed" for a bug at the given time."""

        if bug is None:
            raise ValueError("Bug not found")
        # True and False count as numbers in Python, so they are ruled out
        if (isinstance(warning_ratio, bool)
                or not isinstance(warning_ratio, (int, float))
                or not 0 <= warning_ratio <= 1):
            raise ValueError("Warning ratio must be a number from 0 to 1")
        current = BugWorkflow.read_date(now, "Current date")

        if bug.status in FINISHED_STATUSES:
            return "Completed"
        deadline = BugWorkflow.get_deadline(bug)
        if deadline is None:
            return "No deadline"

        created = BugWorkflow.read_date(bug.created_at, "Created date")
        if current < created:
            raise ValueError("Current date is before the bug was created")
        if current > deadline:
            return "Overdue"
        # this flags the bug once enough of its time has been used
        if current - created > (deadline - created) * warning_ratio:
            return "Due soon"
        return "On track"

    # I made this so private bugs stay hidden, US35 will have the full version
    @staticmethod
    def can_see_bug(bug, user):
        if not bug.private or user.role in PRIVATE_ROLES:
            return True
        return user.username in [bug.reporter, bug.assignee]

    @staticmethod
    def read_choices(value, allowed, name):
        # turns one value or a list into a list, None means no filter
        if value is None:
            return None
        choices = value if isinstance(value, list) else [value]
        if not choices:
            raise ValueError(name + " list is empty")
        for choice in choices:
            if choice not in allowed:
                raise ValueError(name + " is not valid")
        return choices

    @staticmethod
    def read_date_range(date_from, date_to):
        start = None
        end = None
        if date_from is not None:
            start = BugWorkflow.read_date(date_from, "From date")
            # read_date gives the end of the day, but this needs the start
            if len(date_from) == 10:
                start = start.replace(hour=0, minute=0, second=0)
        if date_to is not None:
            end = BugWorkflow.read_date(date_to, "To date")
        if start is not None and end is not None and start > end:
            raise ValueError("From date cannot be after the to date")
        return start, end

    @staticmethod
    def matches_choices(value, choices):
        return choices is None or value in choices

    @staticmethod
    def matches_assignee(bug, assignee):
        if assignee is None:
            return True
        name = assignee.strip().lower()
        if BugWorkflow.is_blank(bug.assignee):
            return name == "unassigned"
        return bug.assignee.lower() == name

    @staticmethod
    def matches_dates(bug, start, end):
        if start is None and end is None:
            return True
        created = BugWorkflow.read_date(bug.created_at, "Created date")
        if start is not None and created < start:
            return False
        return end is None or created <= end

    @staticmethod
    def matches_keyword(bug, keyword):
        if BugWorkflow.is_blank(keyword):
            return True
        keyword = keyword.strip().lower()
        texts = [bug.title, bug.description]
        for comment in bug.comments:
            texts.append(comment.text)
        for text in texts:
            if keyword in text.lower():
                return True
        return False

    @staticmethod
    def newest_first(bugs):
        # if the times are the same, the length puts BUG-2 before BUG-10
        by_id = sorted(bugs, key=lambda bug: (len(bug.bug_id), bug.bug_id))
        return sorted(by_id, key=lambda bug: bug.created_at, reverse=True)

    @staticmethod
    def search_bugs(bugs, user, status=None, severity=None, assignee=None,
                    date_from=None, date_to=None, keyword=None):
        """US15 - As a developer, I want to search and filter bugs by status,
        severity, assignee, date range and keyword so that I can quickly find
        relevant bugs."""

        # the user must have a working account and a real role
        if user is None:
            raise ValueError("User not found")
        if not user.active:
            raise ValueError("This account has been deactivated")
        if user.locked:
            raise ValueError("This account is locked, please contact an admin")
        if user.role not in ROLES:
            raise ValueError("Your role cannot search bugs")

        # check every filter before searching
        statuses = BugWorkflow.read_choices(status, STATUSES, "Status")
        severities = BugWorkflow.read_choices(severity, SEVERITIES, "Severity")
        if assignee is not None and BugWorkflow.is_blank(assignee):
            raise ValueError("Assignee cannot be blank")
        if keyword is not None and not isinstance(keyword, str):
            raise ValueError("Keyword must be text")
        if keyword is not None and BugWorkflow.is_blank(keyword):
            raise ValueError("Keyword cannot be blank")
        start, end = BugWorkflow.read_date_range(date_from, date_to)

        # a bug has to match every filter to be added
        results = []
        for bug in bugs.values():
            if not BugWorkflow.can_see_bug(bug, user):
                continue
            if (BugWorkflow.matches_choices(bug.status, statuses)
                    and BugWorkflow.matches_choices(bug.severity, severities)
                    and BugWorkflow.matches_assignee(bug, assignee)
                    and BugWorkflow.matches_dates(bug, start, end)
                    and BugWorkflow.matches_keyword(bug, keyword)):
                results.append(bug)

        return BugWorkflow.newest_first(results)

    # each link is a dictionary with a "type" and the other bug's "bug_id"
    @staticmethod
    def linked_ids(bug, link_type):
        ids = []
        for link in bug.links:
            if link["type"] == link_type:
                ids.append(link["bug_id"])
        return ids

    @staticmethod
    def blocks_chain_reaches(bugs, start_id, target_id):
        # follows every blocks link from the start, including indirect ones
        to_check = [start_id]
        checked = []
        while to_check:
            current = to_check.pop()
            if current == target_id:
                return True
            # skips bugs already looked at and links to bugs that are gone
            if current in checked or current not in bugs:
                continue
            checked.append(current)
            to_check.extend(BugWorkflow.linked_ids(bugs[current], "blocks"))
        return False

    @staticmethod
    def check_blocks(bugs, bug, other):
        if bug.status == "Closed" or other.status == "Closed":
            raise ValueError("Closed bugs cannot be linked as blocks")
        if BugWorkflow.blocks_chain_reaches(bugs, other.bug_id, bug.bug_id):
            raise ValueError("This link would create a circular dependency")

    @staticmethod
    def check_duplicate(bugs, bug, other):
        # originals never point to another bug, so there can't be a cycle
        if BugWorkflow.linked_ids(bug, "duplicate"):
            raise ValueError(bug.bug_id + " is already a duplicate of "
                             "another bug")
        if BugWorkflow.linked_ids(other, "duplicate"):
            raise ValueError(other.bug_id + " is a duplicate itself, link to "
                             "the original bug instead")
        for existing in bugs.values():
            if bug.bug_id in BugWorkflow.linked_ids(existing, "duplicate"):
                raise ValueError(bug.bug_id + " is the original of another "
                                 "bug, so it cannot be a duplicate")

    @staticmethod
    def link_bugs(bugs, user, bug_id, other_id, link_type):
        """US16 - As a tester, I want to link bugs as duplicates, blocking or
        related so that dependencies are visible and circular links are
        prevented."""

        # the user must have a working account and a suitable role
        if user is None:
            raise ValueError("User not found")
        if not user.active:
            raise ValueError("This account has been deactivated")
        if user.locked:
            raise ValueError("This account is locked, please contact an admin")
        if user.role not in LINK_ROLES:
            raise ValueError("Your role cannot link bugs")

        bug = bugs.get(bug_id)
        other = bugs.get(other_id)
        if bug is None or other is None:
            raise ValueError("Bug not found")
        if bug_id == other_id:
            raise ValueError("A bug cannot be linked to itself")
        if link_type not in LINK_TYPES:
            raise ValueError("Link type is not valid")

        # this is first so a reversed blocks link is reported as circular
        if link_type == "blocks":
            BugWorkflow.check_blocks(bugs, bug, other)
        if (other_id in BugWorkflow.linked_ids(bug, link_type)
                or bug_id in BugWorkflow.linked_ids(other, link_type)):
            raise ValueError("These bugs are already linked as " + link_type)
        if link_type == "duplicate":
            BugWorkflow.check_duplicate(bugs, bug, other)

        # everything is valid, so save the link and record it on both bugs
        bug.links.append({"type": link_type, "bug_id": other_id})
        if link_type in REVERSE_LINKS:
            other.links.append({"type": REVERSE_LINKS[link_type],
                                "bug_id": bug_id})
        time = now_text()
        action, other_action = LINK_ACTIONS[link_type]
        bug.history.append({"action": action + other_id,
                            "user": user.username,
                            "time": time})
        other.history.append({"action": other_action + bug_id,
                              "user": user.username,
                              "time": time})
        return bug

    @staticmethod
    def check_filters(user, filters):
        # returns a copy of the filters that are set if they are all valid
        if not isinstance(filters, dict):
            raise ValueError("Filters must be a dictionary")
        for key in filters:
            if key not in FILTER_KEYS:
                raise ValueError("Filter is not valid: " + str(key))
        for key in ["assignee", "keyword"]:
            value = filters.get(key)
            if value is not None and not isinstance(value, str):
                raise ValueError(key.capitalize() + " must be text")

        # searching no bugs checks the values with the same rules as US15
        BugWorkflow.search_bugs({}, user, **filters)

        # search_bugs ignores None, so it isn't saved
        clean = {}
        for key, value in filters.items():
            if value is None:
                continue
            clean[key] = copy.deepcopy(value)
        if not clean:
            raise ValueError("At least one filter is required")
        return clean

    @staticmethod
    def find_filter_name(own_filters, name):
        # the name as it was saved, or None (ignoring capital letters)
        for saved_name in own_filters:
            if saved_name.lower() == name.strip().lower():
                return saved_name
        return None

    @staticmethod
    def save_search_filter(saved_filters, user, name, filters,
                           overwrite=False):
        """US36 - As a developer, I want to save my search filters so that I
        can rerun common searches quickly."""

        # the user must have a working account and a real role
        if user is None:
            raise ValueError("User not found")
        if not user.active:
            raise ValueError("This account has been deactivated")
        if user.locked:
            raise ValueError("This account is locked, please contact an admin")
        if user.role not in ROLES:
            raise ValueError("Your role cannot save filters")

        if BugWorkflow.is_blank(name):
            raise ValueError("Filter name is required")
        name = name.strip()
        if len(name) > MAX_FILTER_NAME_LENGTH:
            raise ValueError("Filter name must be "
                             + str(MAX_FILTER_NAME_LENGTH)
                             + " characters or fewer")
        if not re.fullmatch(FILTER_NAME_PATTERN, name):
            raise ValueError("Filter name can only have letters, digits, "
                             "spaces, underscores and hyphens")
        clean = BugWorkflow.check_filters(user, filters)

        # saved_filters is a dictionary of username to that user's filters
        own_filters = saved_filters.get(user.username, {})
        existing = BugWorkflow.find_filter_name(own_filters, name)
        if existing is not None and not overwrite:
            raise ValueError("You already have a filter with this name")
        # replacing a filter doesn't add one, so the limit doesn't matter
        if existing is None and len(own_filters) >= MAX_SAVED_FILTERS:
            raise ValueError("You can only save " + str(MAX_SAVED_FILTERS)
                             + " filters")

        # everything is valid, so save it and return a separate copy
        if existing is not None:
            del own_filters[existing]
        own_filters[name] = clean
        saved_filters[user.username] = own_filters
        return copy.deepcopy(clean)

    @staticmethod
    def run_saved_filter(user, name, saved_filters, bugs):
        """US36 - Run one of the user's own saved filters and return the bugs
        that match."""

        # the user must have a working account and a real role
        if user is None:
            raise ValueError("User not found")
        if not user.active:
            raise ValueError("This account has been deactivated")
        if user.locked:
            raise ValueError("This account is locked, please contact an admin")
        if user.role not in ROLES:
            raise ValueError("Your role cannot run filters")

        if BugWorkflow.is_blank(name):
            raise ValueError("Filter name is required")
        if not isinstance(bugs, dict):
            raise ValueError("Bugs must be a dictionary")

        # only this user's filters are looked at
        own_filters = saved_filters.get(user.username)
        if not own_filters:
            raise ValueError("You have no saved filters")
        saved_name = BugWorkflow.find_filter_name(own_filters, name)
        if saved_name is None:
            raise ValueError("Saved filter not found: " + name.strip())

        # the data file could have been changed since the filter was saved
        try:
            filters = BugWorkflow.check_filters(user, own_filters[saved_name])
        except ValueError as error:
            raise ValueError("Saved filter " + saved_name
                             + " is not valid: " + str(error))
        return BugWorkflow.search_bugs(bugs, user, **filters)

    # Sprint 3

    @staticmethod
    def read_preferences(preferences, username):
        # fills in the defaults for anything the watcher has not set
        settings = dict(DEFAULT_PREFERENCES)
        settings.update(preferences.get(username, {}))
        if settings["min_severity"] not in SEVERITIES:
            raise ValueError("Minimum severity is not valid for " + username)
        for event in settings["events"]:
            if event not in NOTIFICATION_EVENTS:
                raise ValueError("Enabled events are not valid for "
                                 + username)
        return settings

    @staticmethod
    def can_be_notified(bug, user, watcher):
        # watcher is None if their account is not in the users dictionary
        if watcher is None or watcher.username == user.username:
            return False
        if not watcher.active or watcher.locked:
            return False
        return BugWorkflow.can_see_bug(bug, watcher)

    @staticmethod
    def wants_notification(bug, event, settings):
        if settings["mute_all"]:
            return False
        # this is before the other preferences because it overrides them
        if bug.severity in SERIOUS_SEVERITIES and event in IMPORTANT_EVENTS:
            return True
        if bug.bug_id in settings["muted_bugs"]:
            return False
        if event not in settings["events"]:
            return False
        # SEVERITIES goes from low to critical, so the positions can be
        # compared
        return (SEVERITIES.index(bug.severity)
                >= SEVERITIES.index(settings["min_severity"]))

    @staticmethod
    def manage_notifications(bug, user, event, preferences, users):
        """US17 - As a team member, I want notifications about bugs I am
        watching based on my preferences so that I do not have to keep checking
        for updates."""

        if bug is None:
            raise ValueError("Bug not found")

        # the user who caused the event must have a working account
        if user is None:
            raise ValueError("User not found")
        if not user.active:
            raise ValueError("This account has been deactivated")
        if user.locked:
            raise ValueError("This account is locked, please contact an admin")

        if event not in NOTIFICATION_EVENTS:
            raise ValueError("Event is not valid")

        # preferences is a dictionary of username to that user's settings
        if preferences is None:
            preferences = {}

        time = now_text()
        message = (bug.bug_id + " (" + bug.title + ") "
                   + EVENT_MESSAGES[event])
        notifications = []
        for username in bug.watchers:
            if not BugWorkflow.can_be_notified(bug, user,
                                               users.get(username)):
                continue
            settings = BugWorkflow.read_preferences(preferences, username)
            if BugWorkflow.wants_notification(bug, event, settings):
                notifications.append({"recipient": username,
                                      "bug_id": bug.bug_id,
                                      "event": event,
                                      "message": message,
                                      "created_at": time})

        # the history only changes if somebody was notified
        if notifications:
            bug.history.append({"action": "Notifications created for " + event
                                          + ": " + str(len(notifications)),
                                "user": user.username,
                                "time": time})
        return notifications

    @staticmethod
    def check_condition(condition):
        # returns a clean copy of the condition if it is valid
        field = condition.get("field")
        operator = condition.get("operator")
        value = condition.get("value")
        if field not in list(CONDITION_FIELDS):
            raise ValueError("Condition field is not valid")
        if operator not in SINGLE_OPERATORS + LIST_OPERATORS:
            raise ValueError("Condition operator is not valid")
        if operator in LIST_OPERATORS:
            if not isinstance(value, list) or not value:
                raise ValueError("Condition needs a list of values for "
                                 + operator)
            choices = value
        else:
            choices = [value]

        allowed = CONDITION_FIELDS[field]
        for choice in choices:
            if not isinstance(choice, str) or BugWorkflow.is_blank(choice):
                raise ValueError("Condition value is required")
            if allowed is not None and choice not in allowed:
                raise ValueError("Condition value is not a valid " + field)
        if operator in LIST_OPERATORS:
            value = list(value)
        return {"field": field, "operator": operator, "value": value}

    @staticmethod
    def check_action(action):
        # returns a clean copy of the action if it is valid
        action_type = action.get("type")
        value = action.get("value")
        if action_type not in ACTION_TYPES:
            raise ValueError("Action is not valid")
        if not isinstance(value, str) or BugWorkflow.is_blank(value):
            raise ValueError("Action value is required")
        value = value.strip()
        if (action_type == "set_priority"
                and value not in PRIORITIES + [ESCALATE]):
            raise ValueError("Priority is not valid")
        if action_type == "notify" and value not in NOTIFY_TARGETS:
            raise ValueError("Notify must be reporter, assignee or watchers")
        if action_type == "add_comment" and len(value) > MAX_COMMENT_LENGTH:
            raise ValueError("Comment is over the character limit")
        return {"type": action_type, "value": value}

    @staticmethod
    def create_automation_rule(user, rules, name, event, conditions, actions):
        """US18 - As a project manager, I want to create if-then automation
        rules, such as escalating priority when a deadline is breached, so that
        routine actions happen without manual effort."""

        # the user must have a working account and a suitable role
        if user is None:
            raise ValueError("User not found")
        if not user.active:
            raise ValueError("This account has been deactivated")
        if user.locked:
            raise ValueError("This account is locked, please contact an admin")
        if user.role not in RULE_ROLES:
            raise ValueError("Your role cannot create automation rules")

        # names must be unique (ignoring capital letters)
        if BugWorkflow.is_blank(name):
            raise ValueError("Rule name is required")
        name = name.strip()
        for existing in rules:
            if existing["name"].lower() == name.lower():
                raise ValueError("A rule with this name already exists")

        if event not in NOTIFICATION_EVENTS:
            raise ValueError("Event is not valid")
        # a rule with no conditions runs every time the event happens
        if conditions is None:
            conditions = []
        if not actions:
            raise ValueError("At least one action is required")

        # everything else is checked here before the rule is saved
        rule = {"name": name,
                "event": event,
                "conditions": [BugWorkflow.check_condition(condition)
                               for condition in conditions],
                "actions": [BugWorkflow.check_action(action)
                            for action in actions],
                "enabled": True}
        rules.append(rule)
        return rule

    @staticmethod
    def conditions_met(bug, conditions):
        # every condition has to be true
        for condition in conditions:
            actual = getattr(bug, condition["field"])
            if condition["field"] == "assignee" and not actual:
                actual = UNASSIGNED
            if condition["operator"] in LIST_OPERATORS:
                matches = actual in condition["value"]
            else:
                matches = actual == condition["value"]
            # != and not in are the opposite of == and in
            if condition["operator"] in ["!=", "not in"]:
                matches = not matches
            if not matches:
                return False
        return True

    # The functions below return None if the action would change nothing

    @staticmethod
    def rule_priority(bug, value):
        old = bug.priority
        new = value
        if value == ESCALATE:
            # min stops this going past the highest priority
            position = min(PRIORITIES.index(old) + 1, len(PRIORITIES) - 1)
            new = PRIORITIES[position]
        if new == old:
            return None
        bug.priority = new
        return {"result": "Priority changed from " + old + " to " + new}

    @staticmethod
    def rule_assign(bug, username, users):
        # the same limits as assign_bug, but it skips instead of an error so
        # that the other actions still happen
        person = users.get(username)
        if person is None or person.role != "developer":
            return None
        if not person.active or person.locked:
            return None
        if bug.status in FINISHED_STATUSES or bug.assignee == username:
            return None
        bug.assignee = username
        return {"result": "Assigned to " + username}

    @staticmethod
    def rule_tag(bug, tag):
        for existing in bug.tags:
            if existing.lower() == tag.lower():
                return None
        bug.tags.append(tag)
        return {"result": "Tag added: " + tag}

    @staticmethod
    def rule_comment(bug, text):
        # closed bugs cannot have new comments (US22)
        if bug.status == "Closed":
            return None
        comment_id = bug.bug_id + "-C" + str(len(bug.comments) + 1)
        bug.comments.append(Comment(comment_id, AUTOMATION_USER, text))
        return {"result": "Comment added: " + text}

    @staticmethod
    def rule_notify(bug, target, event, users):
        # makes the same dictionaries as US17, nothing is sent
        if target == "watchers":
            usernames = bug.watchers
        else:
            usernames = [getattr(bug, target)]
        message = (bug.bug_id + " (" + bug.title + ") "
                   + EVENT_MESSAGES[event])
        notifications = []
        for username in usernames:
            person = users.get(username)
            if person is None or not person.active or person.locked:
                continue
            if BugWorkflow.can_see_bug(bug, person):
                notifications.append({"recipient": username,
                                      "bug_id": bug.bug_id,
                                      "event": event,
                                      "message": message,
                                      "created_at": now_text()})
        if not notifications:
            return None
        return {"result": "Notifications created for " + target + ": "
                          + str(len(notifications)),
                "notifications": notifications}

    @staticmethod
    def run_action(bug, action, event, users):
        value = action["value"]
        if action["type"] == "set_priority":
            return BugWorkflow.rule_priority(bug, value)
        if action["type"] == "assign_to":
            return BugWorkflow.rule_assign(bug, value, users)
        if action["type"] == "add_tag":
            return BugWorkflow.rule_tag(bug, value)
        if action["type"] == "add_comment":
            return BugWorkflow.rule_comment(bug, value)
        return BugWorkflow.rule_notify(bug, value, event, users)

    @staticmethod
    def apply_automation_rules(bug, rules, event, users):
        """US18 - Run every enabled rule for an event and return a list of
        what was applied. Changes made by a rule can set off more rules."""

        if bug is None:
            raise ValueError("Bug not found")
        if event not in NOTIFICATION_EVENTS:
            raise ValueError("Event is not valid")

        applied = []
        # a rule's name is saved here so it can only run once for this event
        already_run = []
        events = [event]
        while events:
            current = events.pop(0)
            for rule in rules:
                if not rule["enabled"] or rule["event"] != current:
                    continue
                if rule["name"] in already_run:
                    continue
                if not BugWorkflow.conditions_met(bug, rule["conditions"]):
                    continue
                # this is saved so it is clear why the other rules didn't run
                if len(already_run) >= MAX_RULES_PER_EVENT:
                    bug.history.append({"action": "Automation stopped at the "
                                                  "limit of "
                                                  + str(MAX_RULES_PER_EVENT)
                                                  + " rules",
                                        "user": AUTOMATION_USER,
                                        "time": now_text()})
                    return applied
                already_run.append(rule["name"])

                for action in rule["actions"]:
                    outcome = BugWorkflow.run_action(bug, action, current,
                                                     users)
                    if outcome is None:
                        continue
                    bug.history.append({"action": outcome["result"],
                                        "user": AUTOMATION_USER,
                                        "time": now_text(),
                                        "rule": rule["name"]})
                    entry = {"rule": rule["name"], "action": action["type"]}
                    entry.update(outcome)
                    applied.append(entry)
                    if action["type"] in ACTION_EVENTS:
                        events.append(ACTION_EVENTS[action["type"]])
        return applied

    @staticmethod
    def resolution_hours(bug):
        # None if the dates are missing, not valid or the wrong way round
        try:
            created = BugWorkflow.read_date(bug.created_at, "Created date")
            resolved = BugWorkflow.read_date(bug.resolved_at, "Resolved date")
        except ValueError:
            return None
        if resolved < created:
            return None
        return (resolved - created).total_seconds() / 3600

    @staticmethod
    def average_hours(records):
        # each record is a bug and its hours, which can be None
        times = [hours for bug, hours in records if hours is not None]
        if not times:
            return None
        return round(sum(times) / len(times), 2)

    @staticmethod
    def group_records(records, field):
        groups = {}
        for value in GROUP_VALUES[field]:
            matching = [record for record in records
                        if getattr(record[0], field) == value]
            groups[value] = {
                "count": len(matching),
                "average_hours": BugWorkflow.average_hours(matching)}
        return groups

    @staticmethod
    def generate_summary_report(bugs, user, date_from=None, date_to=None,
                                group_by="status"):
        """US20 - As a project manager, I want a summary report of bugs by
        severity and status with average resolution time so that I can judge
        quality trends over a chosen period."""

        # the user must have a working account and a suitable role
        if user is None:
            raise ValueError("User not found")
        if not user.active:
            raise ValueError("This account has been deactivated")
        if user.locked:
            raise ValueError("This account is locked, please contact an admin")
        if user.role not in REPORT_ROLES:
            raise ValueError("Your role cannot view reports")

        if not isinstance(bugs, list):
            raise ValueError("Bugs must be a list")
        if group_by not in list(REPORT_GROUPS):
            raise ValueError("Group by must be severity, status or both")
        start, end = BugWorkflow.read_date_range(date_from, date_to)

        records = []
        resolved = 0
        skipped = 0
        for bug in bugs:
            # without a valid created date it can't be placed in the period
            try:
                in_period = BugWorkflow.matches_dates(bug, start, end)
            except ValueError:
                skipped = skipped + 1
                continue
            if not in_period:
                continue
            hours = None
            if bug.status in FINISHED_STATUSES:
                resolved = resolved + 1
                hours = BugWorkflow.resolution_hours(bug)
                if hours is None:
                    skipped = skipped + 1
            records.append((bug, hours))

        return {"date_from": date_from,
                "date_to": date_to,
                "groups": {field: BugWorkflow.group_records(records, field)
                           for field in REPORT_GROUPS[group_by]},
                "totals": {
                    "total": len(records),
                    "open": len(records) - resolved,
                    "resolved": resolved,
                    "average_hours": BugWorkflow.average_hours(records)},
                "skipped": skipped}

    @staticmethod
    def hours_text(hours):
        if hours is None:
            return "not available"
        return str(hours) + " hours"

    # I made this separate so the report can be saved or shown on its own
    @staticmethod
    def format_summary_report(report):
        """US20 - Turn a summary report into text for the console."""
        totals = report["totals"]
        lines = ["Bug summary report",
                 "From: " + (report["date_from"] or "any date"),
                 "To: " + (report["date_to"] or "any date"),
                 "Total bugs: " + str(totals["total"]),
                 "Open bugs: " + str(totals["open"]),
                 "Resolved or closed bugs: " + str(totals["resolved"]),
                 "Average resolution time: "
                 + BugWorkflow.hours_text(totals["average_hours"])]
        for field, groups in report["groups"].items():
            lines.append("")
            lines.append("By " + field + ":")
            for value, group in groups.items():
                lines.append("  " + value + ": " + str(group["count"])
                             + " (average: "
                             + BugWorkflow.hours_text(group["average_hours"])
                             + ")")
        # this is only shown if there was a problem
        if report["skipped"] > 0:
            lines.append("")
            lines.append("Bugs skipped because of their dates: "
                         + str(report["skipped"]))
        return "\n".join(lines)
