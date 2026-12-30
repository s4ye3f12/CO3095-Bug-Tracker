import unittest

from source.bug_evidence import BugEvidence
from source.models import Bug, Project, User


class TestUS44(unittest.TestCase):
    """US-44 tests using equivalence partitioning."""

    def setUp(self):
        self.user = User("sam", "", "developer")
        self.project = Project("Demo", "sam")
        self.bug = Bug("BUG-1", "Login", "Details", "Demo", "alex", "low", "low")
        self.bug.reproduction_steps = "Click login"
        self.bugs = {"BUG-1": self.bug}
        self.run_story = BugEvidence.replace_attachment

    def test_two_replacements_retain_history(self):
        self.bug.attachments = [{"filename": "a.txt", "size": 10}]
        for name in ("b.txt", "c.txt"):
            self.run_story(self.bug, self.user, "a.txt", {"filename": name, "size": 12}, "update")
        self.assertEqual(self.bug.attachments[0]["filename"], "c.txt")
        self.assertEqual([v["previous"]["filename"] for v in self.bug.attachment_versions["a.txt"]],
                         ["a.txt", "b.txt"])

    def test_bad_files_leave_history_empty(self):
        self.bug.attachments = [{"filename": "a.txt", "size": 10}]
        for name in ("../bad.txt", "bad.exe"):
            with self.assertRaises(ValueError):
                self.run_story(self.bug, self.user, "a.txt", {"filename": name, "size": 3}, "x")
        self.assertEqual(self.bug.attachment_versions, {})

    def test_content_survives_a_second_replacement(self):
        import json
        self.bug.attachments = [{"filename": "a.txt", "size": 3, "content_b64": "b2xk"}]
        for data in ("bmV3", "ZW5k"):
            self.run_story(self.bug, self.user, "a.txt",
                           {"filename": "a.txt", "size": 3, "content_b64": data}, "Correction")
        history = json.loads(json.dumps(self.bug.attachment_versions))
        self.assertEqual([v["previous"]["content_b64"] for v in history["a.txt"]],
                         ["b2xk", "bmV3"])
        self.assertEqual(self.bug.attachments[0]["content_b64"], "ZW5k")

    def test_bad_or_missing_payload_preserves_original(self):
        original = {"filename": "a.txt", "size": 3, "content_b64": "b2xk"}
        self.bug.attachments = [original.copy()]
        for extra in ({}, {"content_b64": "!"}, {"content_b64": "YQ=="}):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                self.run_story(self.bug, self.user, "a.txt",
                               {"filename": "b.txt", "size": 3, **extra}, "Correction")
        self.assertEqual(self.bug.attachments, [original])
        self.assertEqual(self.bug.attachment_versions, {})
