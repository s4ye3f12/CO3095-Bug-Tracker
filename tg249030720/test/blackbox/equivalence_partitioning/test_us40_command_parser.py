# US40 - Short commands
# Black-box technique: Equivalence Partitioning

import unittest

from source.command_parser import CommandParser


class TestCommandParserEquivalencePartitioning(unittest.TestCase):

    # valid: a command with no arguments
    def test_help(self):
        result = CommandParser.parse_command("help")
        self.assertEqual(result, {"command": "help"})

    # valid: a command with a bug ID, in capitals
    def test_view_capitals(self):
        result = CommandParser.parse_command("VIEW 12")
        self.assertEqual(result, {"command": "view", "bug_id": 12})

    # valid: assign with a bug ID and a username
    def test_assign(self):
        result = CommandParser.parse_command("assign 3 sam")
        self.assertEqual(result["username"], "sam")

    # invalid: nothing typed
    def test_empty(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("   ")

    # invalid: unknown command
    def test_unknown(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("delete 3")

    # invalid: help with something after it
    def test_help_extra(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("help me")

    # invalid: bug ID missing
    def test_missing_id(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view")

    # invalid: bug ID is not a number
    def test_id_not_number(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view abc")

    # invalid: assign with the wrong number of words
    def test_assign_wrong_words(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("assign 3")

    # invalid: view with the wrong number of words
    def test_view_wrong_words(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("close 3 4")


if __name__ == "__main__":
    unittest.main()
