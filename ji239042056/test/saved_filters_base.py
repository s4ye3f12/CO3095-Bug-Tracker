import copy
import unittest

from source.bug_workflow import BugWorkflow
from source.models import Bug, User


class SavedFiltersBase(unittest.TestCase):
    """Shared set up for the US36 saved filter tests."""

    def setUp(self):
        self.user = User("jen", "hash", "developer")
        self.saved = {}
        self.bugs = {}

    def add_bug(self, **changes):
        bug_id = "BUG-" + str(len(self.bugs) + 1)
        bug = Bug(bug_id, "Login fails", "No effect", "Website", "tom",
                  "high", "low")
        bug.created_at = "2026-01-10T12:00:00"
        for name, value in changes.items():
            setattr(bug, name, value)
        self.bugs[bug_id] = bug
        return bug

    def save(self, name="My filter", filters=None, **options):
        # saves a filter for open bugs unless another one is given
        if filters is None:
            filters = {"status": "Open"}
        return BugWorkflow.save_search_filter(self.saved, self.user, name,
                                              filters, **options)

    def run_filter(self, name="My filter"):
        return BugWorkflow.run_saved_filter(self.user, name, self.saved,
                                            self.bugs)

    def assert_save_error(self, message, name="My filter", filters=None,
                          **options):
        # the right error is raised and the saved filters are not changed
        before = copy.deepcopy(self.saved)
        with self.assertRaises(ValueError) as error:
            self.save(name, filters, **options)
        self.assertIn(message, str(error.exception))
        self.assertEqual(self.saved, before)

    def assert_run_error(self, message, name="My filter"):
        with self.assertRaises(ValueError) as error:
            self.run_filter(name)
        self.assertIn(message, str(error.exception))
