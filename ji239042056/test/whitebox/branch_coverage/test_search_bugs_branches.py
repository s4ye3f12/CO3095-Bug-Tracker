import unittest

from source.bug_workflow import BugWorkflow
from source.constants import STATUSES
from ji239042056.test.search_bugs_base import SearchBugsBase


class TestSearchBugsBranches(SearchBugsBase):
    """US15 - branch coverage tests for search_bugs and its helpers."""

    # Technique: branch coverage - 'user is None' is true
    def test_user_is_none(self):
        self.user = None
        self.assert_rejected("User not found")

    # Technique: branch coverage - 'not user.active' is true
    def test_user_not_active(self):
        self.user.active = False
        self.assert_rejected("deactivated")

    # Technique: branch coverage - 'user.locked' is true
    def test_user_locked(self):
        self.user.locked = True
        self.assert_rejected("locked")

    # Technique: branch coverage - ROLES check is true
    def test_role_not_allowed(self):
        self.user.role = "guest"
        self.assert_rejected("Your role cannot")

    # Technique: branch coverage - blank assignee check is true
    def test_assignee_is_blank(self):
        self.assert_rejected("Assignee cannot be blank", assignee="")

    # Technique: branch coverage - keyword text check is true
    def test_keyword_not_text(self):
        self.assert_rejected("Keyword must be text", keyword=5)

    # Technique: branch coverage - blank keyword check is true
    def test_keyword_is_blank(self):
        self.assert_rejected("Keyword cannot be blank", keyword="")

    # Technique: branch coverage - the loop never runs
    def test_no_bugs(self):
        self.assert_found([])

    # Technique: branch coverage - every filter check is false, bug is added
    def test_bug_is_added(self):
        bug = self.add_bug()
        self.assert_found([bug])

    # Technique: branch coverage - each check in the loop skips one bug
    def test_each_skip(self):
        self.add_bug(private=True)
        self.add_bug(status="Closed")
        self.add_bug(severity="low")
        self.add_bug(assignee="ben")
        bug = self.add_bug()
        self.assert_found([bug], status="Open", severity="high",
                          assignee="unassigned")

    # Technique: branch coverage - can_see_bug, each part of the check
    def test_can_see_bug(self):
        bug = self.add_bug()
        self.assertTrue(BugWorkflow.can_see_bug(bug, self.user))
        bug.private = True
        self.assertFalse(BugWorkflow.can_see_bug(bug, self.user))
        self.user.role = "admin"
        self.assertTrue(BugWorkflow.can_see_bug(bug, self.user))

    # Technique: branch coverage - read_choices with None, one value and a list
    def test_read_choices(self):
        cases = [(None, None), ("Open", ["Open"]), (["Open"], ["Open"])]
        for value, expected in cases:
            with self.subTest(value=value):
                result = BugWorkflow.read_choices(value, STATUSES, "Status")
                self.assertEqual(result, expected)

    # Technique: branch coverage - both errors in read_choices
    def test_read_choices_errors(self):
        self.assert_rejected("Status list is empty", status=[])
        self.assert_rejected("Status is not valid", status=["Open", "bad"])

    # Technique: branch coverage - read_date_range with and without each date
    def test_read_date_range(self):
        read = BugWorkflow.read_date_range
        self.assertEqual(read(None, None), (None, None))
        self.assertEqual(read("2026-01-10", None)[0].hour, 0)
        self.assertEqual(read("2026-01-10T09:00:00", None)[0].hour, 9)
        self.assertEqual(read(None, "2026-01-10")[1].hour, 23)

    # Technique: branch coverage - 'start > end' is true
    def test_dates_wrong_way_round(self):
        self.assert_rejected("From date cannot be after",
                             date_from="2026-02-01", date_to="2026-01-01")

    # Technique: branch coverage - matches_assignee, all three returns
    def test_matches_assignee(self):
        bug = self.add_bug()
        self.assertTrue(BugWorkflow.matches_assignee(bug, None))
        self.assertTrue(BugWorkflow.matches_assignee(bug, "unassigned"))
        bug.assignee = "amy"
        self.assertFalse(BugWorkflow.matches_assignee(bug, "unassigned"))

    # Technique: branch coverage - matches_dates, too early, too late and
    # inside
    def test_matches_dates(self):
        bug = self.add_bug()
        self.assert_found([], date_from="2026-01-11")
        self.assert_found([], date_to="2026-01-09")
        self.assert_found([bug], date_from="2026-01-09")

    # Technique: branch coverage - the created date on a bug is broken
    def test_broken_created_date(self):
        self.add_bug(created_at="bad")
        self.assert_rejected("Created date is not", date_from="2026-01-01")

    # Technique: branch coverage - matches_keyword, comment loop runs and the
    # text loop finds a match, then finishes without one
    def test_matches_keyword(self):
        bug = self.add_bug()
        self.add_comment(bug, "Seen on mobile")
        self.assert_found([bug], keyword="mobile")
        self.assert_found([], keyword="tablet")


if __name__ == "__main__":
    unittest.main()
