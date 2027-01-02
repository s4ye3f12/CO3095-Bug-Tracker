import unittest

from ji239042056.test.submit_bug_base import SubmitBugBase


# Test the smallest and biggest values we allow, and the ones
# just outside them, so we know the limits are in the right place
class TestSubmitBugBoundaries(SubmitBugBase):
    """US11 - boundary value analysis tests for submit_bug."""

    # Technique: boundary value analysis - title length 0, just below the
    # minimum
    def test_title_empty(self):
        self.assert_rejected("Title is required", title="")

    # Technique: boundary value analysis - title length 1, the minimum
    def test_title_one_character(self):
        self.assertEqual(self.submit(title="a").title, "a")

    # Technique: boundary value analysis - title length 99, just below the
    # maximum
    def test_title_99_characters(self):
        self.assertEqual(len(self.submit(title="a" * 99).title), 99)

    # Technique: boundary value analysis - title length 100, the maximum
    def test_title_100_characters(self):
        self.assertEqual(len(self.submit(title="a" * 100).title), 100)

    # Technique: boundary value analysis - title length 101, just above the
    # maximum
    def test_title_101_characters(self):
        self.assert_rejected("100 characters or fewer", title="a" * 101)

    # Technique: boundary value analysis - description length 1, the minimum
    def test_description_one_character(self):
        self.assertEqual(self.submit(description="a").description, "a")

    # Technique: boundary value analysis - description length 0, below the
    # minimum
    def test_description_empty(self):
        self.assert_rejected("Description is required", description="")

    # Technique: boundary value analysis - steps length 1, the minimum
    def test_steps_one_character(self):
        bug = self.submit(reproduction_steps="a")
        self.assertEqual(bug.reproduction_steps, "a")

    # Technique: boundary value analysis - size 0, just below the minimum
    def test_attachment_0_bytes(self):
        files = [{"filename": "a.png", "size": 0}]
        self.assert_rejected("Attachment is empty", attachments=files)

    # Technique: boundary value analysis - size 1, the minimum
    def test_attachment_1_byte(self):
        files = [{"filename": "a.png", "size": 1}]
        self.assertEqual(self.submit(attachments=files).attachments, files)

    # Technique: boundary value analysis - size 5 MB, the maximum
    def test_attachment_exactly_5_mb(self):
        files = [{"filename": "a.png", "size": 5242880}]
        self.assertEqual(self.submit(attachments=files).attachments, files)

    # Technique: boundary value analysis - size 5 MB + 1, above the maximum
    def test_attachment_one_byte_over_5_mb(self):
        files = [{"filename": "a.png", "size": 5242881}]
        self.assert_rejected("larger than 5 MB", attachments=files)

    # Technique: boundary value analysis - 1 and 4 parts are outside the
    # limits 2 to 3
    def test_version_number_of_parts(self):
        for version in ["1", "1.2.3.4"]:
            with self.subTest(version=version):
                self.assert_rejected("Version must look like",
                                     version=version)

    # Technique: boundary value analysis - an empty list, the smallest
    # number of files
    def test_no_attachments(self):
        self.assertEqual(self.submit(attachments=[]).attachments, [])

    # Technique: boundary value analysis - low, mid-range and high title
    # lengths inside the limits 1 to 100
    def test_title_low_mid_range_and_high(self):
        for length in [10, 50, 90]:
            with self.subTest(length=length):
                title = "a" * length
                self.assertEqual(self.submit(title=title).title, title)

    # Technique: boundary value analysis - low, mid-range and high sizes
    # inside the limits 1 byte to 5 MB
    def test_attachment_low_mid_range_and_high(self):
        for number, size in enumerate([500000, 2621440, 4700000]):
            with self.subTest(size=size):
                files = [{"filename": "a.png", "size": size}]
                bug = self.submit(title="Bug " + str(number),
                                  attachments=files)
                self.assertEqual(bug.attachments, files)


if __name__ == "__main__":
    unittest.main()
