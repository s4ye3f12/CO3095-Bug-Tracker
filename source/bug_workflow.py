class BugWorkflow:
    """User stories US11, US12, US13, US14, US15, US16, US17, US18, US20 and
    US36."""

    # Sprint 1

    @staticmethod
    def submit_bug(bugs, user, project, title, description, severity,
                   priority, component="General", version=""):
        """US11 - As a tester, I want to submit a bug with title, description,
        severity, priority, version, reproduction steps and validated
        attachments so that developers receive complete, usable reports."""
        pass

    @staticmethod
    def transition_status(bug, user, new_status, resolution=None):
        """US12 - As a developer, I want bugs to move only through allowed
        status transitions (Open, In Progress, Resolved, Closed, Reopened)
        based on role so that nobody can skip workflow steps."""
        pass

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
