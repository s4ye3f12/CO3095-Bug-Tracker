import unittest

from source.bug_workflow import BugWorkflow
from source.models import Bug, User


class SummaryReportBase(unittest.TestCase):
    """Shared set up for the US20 summary report tests."""

    def setUp(self):
        self.user = User("jen", "hash", "project manager")
        self.bugs = []

    def add_bug(self, **changes):
        # a bug is open and was created on 10 January unless this is changed
        bug = Bug("BUG-" + str(len(self.bugs) + 1), "Login fails",
                  "No effect", "Website", "tom", "high", "low")
        bug.created_at = "2026-01-10T12:00:00"
        for name, value in changes.items():
            setattr(bug, name, value)
        self.bugs.append(bug)
        return bug

    def add_resolved(self, resolved_at, **changes):
        return self.add_bug(status=changes.pop("status", "Resolved"),
                            resolved_at=resolved_at, **changes)

    def report(self, **options):
        return BugWorkflow.generate_summary_report(self.bugs, self.user,
                                                   **options)

    def total(self, **options):
        return self.report(**options)["totals"]["total"]

    def counts(self, field, **options):
        groups = self.report(**options)["groups"][field]
        return {value: group["count"] for value, group in groups.items()}

    def assert_rejected(self, message, **options):
        with self.assertRaises(ValueError) as error:
            self.report(**options)
        self.assertIn(message, str(error.exception))
