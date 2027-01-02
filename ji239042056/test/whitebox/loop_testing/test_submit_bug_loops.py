import unittest

from source.bug_workflow import BugWorkflow
from ji239042056.test.submit_bug_base import SubmitBugBase


# There is no maximum for these loops, so n = 5 is used.
class TestSubmitBugLoops(SubmitBugBase):
    """US11 - loop testing tests for submit_bug."""

    def check_attachments(self, count):
        files = [{"filename": str(number) + ".png", "size": 1}
                 for number in range(count)]
        self.assertEqual(self.submit(attachments=files).attachments, files)
        if files:
            # the last file is still checked
            files[-1]["size"] = 0
            self.assert_rejected(str(count - 1) + ".png", title="Other",
                                 attachments=files)

    def check_titles(self, count):
        for number in range(count):
            self.submit(title="Title " + str(number))
        self.assertEqual(self.submit(title="New").title, "New")
        if count:
            self.assert_rejected("already exists",
                                 title="Title " + str(count - 1))

    def check_bug_ids(self, count):
        # the IDs after the number of bugs are taken, so each one is tried
        bugs = {"BUG-" + str(number): None
                for number in range(count + 1, count * 2 + 1)}
        self.assertEqual(BugWorkflow.next_bug_id(bugs),
                         "BUG-" + str(count * 2 + 1))

    # Technique: loop testing - attachments loop, skipped
    def test_attachments_skip(self):
        self.check_attachments(0)

    # Technique: loop testing - attachments loop, 1 iteration
    def test_attachments_one(self):
        self.check_attachments(1)

    # Technique: loop testing - attachments loop, 2 iterations
    def test_attachments_two(self):
        self.check_attachments(2)

    # Technique: loop testing - attachments loop, n - 1 = 4 iterations
    def test_attachments_n_minus_1(self):
        self.check_attachments(4)

    # Technique: loop testing - attachments loop, n = 5 iterations
    def test_attachments_n(self):
        self.check_attachments(5)

    # Technique: loop testing - attachments loop, n + 1 = 6 iterations
    def test_attachments_n_plus_1(self):
        self.check_attachments(6)

    # Technique: loop testing - existing bugs loop, skipped
    def test_titles_skip(self):
        self.check_titles(0)

    # Technique: loop testing - existing bugs loop, 1 iteration
    def test_titles_one(self):
        self.check_titles(1)

    # Technique: loop testing - existing bugs loop, 2 iterations
    def test_titles_two(self):
        self.check_titles(2)

    # Technique: loop testing - existing bugs loop, n - 1 = 4 iterations
    def test_titles_n_minus_1(self):
        self.check_titles(4)

    # Technique: loop testing - existing bugs loop, n = 5 iterations
    def test_titles_n(self):
        self.check_titles(5)

    # Technique: loop testing - existing bugs loop, n + 1 = 6 iterations
    def test_titles_n_plus_1(self):
        self.check_titles(6)

    # Technique: loop testing - 'while' loop in next_bug_id, skipped
    def test_bug_ids_skip(self):
        self.check_bug_ids(0)

    # Technique: loop testing - 'while' loop in next_bug_id, 1 iteration
    def test_bug_ids_one(self):
        self.check_bug_ids(1)

    # Technique: loop testing - 'while' loop in next_bug_id, 2 iterations
    def test_bug_ids_two(self):
        self.check_bug_ids(2)

    # Technique: loop testing - 'while' loop in next_bug_id, n - 1 = 4
    # iterations
    def test_bug_ids_n_minus_1(self):
        self.check_bug_ids(4)

    # Technique: loop testing - 'while' loop in next_bug_id, n = 5 iterations
    def test_bug_ids_n(self):
        self.check_bug_ids(5)

    # Technique: loop testing - 'while' loop in next_bug_id, n + 1 = 6
    # iterations
    def test_bug_ids_n_plus_1(self):
        self.check_bug_ids(6)


if __name__ == "__main__":
    unittest.main()
