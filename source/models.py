from datetime import datetime

def now_text():

    return datetime.now().isoformat(timespec="seconds")


class User:

    def __init__(self, username, password_hash, role):
        self.username = username
        self.password_hash = password_hash
        self.role = role
        self.active = True
        self.locked = False
        self.failed_attempts = 0


class Project:

    def __init__(self, name, manager):
        self.name = name
        self.managers = [manager]
        self.components = ["General"]

        self.versions = []
        self.archived_versions = []


class Bug:

    def __init__(self, bug_id, title, description, project, reporter,
                 severity, priority):
        self.bug_id = bug_id
        self.title = title
        self.description = description
        self.project = project
        self.reporter = reporter
        self.severity = severity
        self.priority = priority
        self.status = "Open"
        self.assignee = None
        self.component = "General"
        self.version = ""
        self.private = False
        self.created_at = now_text()
        self.resolved_at = None
        self.comments = []
        self.watchers = []
        self.links = []
        self.tags = []
        self.history = []

        self.alias = None
        self.reproduction_attempts = []
        self.attachments = []
        self.attachment_versions = {}
        self.votes = []
        self.patch_reviews = []
        self.external_references = []
        self.revision = 0


class Comment:

    def __init__(self, comment_id, author, text):
        self.comment_id = comment_id
        self.author = author
        self.text = text
        self.created_at = now_text()
        self.edited = False