# US40 - Short commands
# White-box technique: Branch Coverage

import unittest

from source.command_parser import CommandParser


class TestCommandParserBranchCoverage(unittest.TestCase):

    # "no text" True
    def test_no_text_true(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("")

    # "unknown command" True
    def test_unknown_true(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("delete 3")

    # "help or exit" True, "extra words" True
    def test_extra_words_true(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("help me")

    # "help or exit" True, "extra words" False
    def test_extra_words_false(self):
        result = CommandParser.parse_command("help")
        self.assertEqual(result, {"command": "help"})

    # "help or exit" False, "no bug ID" True
    def test_no_id_true(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view")

    # "bad bug ID" True
    def test_bad_id_true(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view abc")

    # "assign" True, "wrong words" True
    def test_assign_wrong_true(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("assign 3")

    # "assign" True, "wrong words" False
    def test_assign_wrong_false(self):
        result = CommandParser.parse_command("assign 3 sam")
        self.assertEqual(result["username"], "sam")

    # "assign" False, "wrong words" True
    def test_view_wrong_true(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view 3 4")

    # "assign" False, "wrong words" False
    def test_view_wrong_false(self):
        result = CommandParser.parse_command("view 12")
        self.assertEqual(result, {"command": "view", "bug_id": 12})


if __name__ == "__main__":
    unittest.main()
