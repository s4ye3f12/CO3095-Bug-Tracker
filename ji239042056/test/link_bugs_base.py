import copy
import unittest

from source.bug_workflow import BugWorkflow
from source.models import Bug, User


class LinkBugsBase(unittest.TestCase):
    """Shared set up for the US16 link_bugs tests."""

    def setUp(self):
        self.user = User("jen", "hash", "tester")
        self.bugs = {}
        for number in range(1, 5):
            bug_id = "BUG-" + str(number)
            self.bugs[bug_id] = Bug(bug_id, "Title " + str(number),
                                    "No effect", "Website", "tom", "high",
                                    "urgent")

    def link(self, bug_id="BUG-1", other_id="BUG-2", link_type="related"):
        return BugWorkflow.link_bugs(self.bugs, self.user, bug_id, other_id,
                                     link_type)

    def links(self, bug_id):
        # makes the links shorter to compare, like ("blocks", "BUG-2")
        return [(link["type"], link["bug_id"])
                for link in self.bugs[bug_id].links]

    def saved_data(self):
        return {bug_id: (copy.deepcopy(bug.links), copy.deepcopy(bug.history))
                for bug_id, bug in self.bugs.items()}

    def assert_rejected(self, message, bug_id="BUG-1", other_id="BUG-2",
                        link_type="related"):
        # the right error is raised and none of the bugs are changed
        before = self.saved_data()
        with self.assertRaises(ValueError) as error:
            self.link(bug_id, other_id, link_type)
        self.assertIn(message, str(error.exception))
        self.assertEqual(self.saved_data(), before)
