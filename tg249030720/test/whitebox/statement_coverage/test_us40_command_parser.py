# US40 - Short commands
# White-box technique: Statement Coverage

import unittest

from source.command_parser import CommandParser


class TestCommandParserStatementCoverage(unittest.TestCase):

    # Runs "Please type a command"
    def test_empty(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("")

    # Runs "Unknown command, type help for a list"
    def test_unknown(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("delete 3")

    # Runs "This command doesn't take anything else"
    def test_help_extra(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("help me")

    # Runs the return for help
    def test_help(self):
        result = CommandParser.parse_command("help")
        self.assertEqual(result, {"command": "help"})

    # Runs "Please give a bug ID"
    def test_missing_id(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view")

    # Runs "Bug ID must be a positive number"
    def test_bad_id(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view abc")

    # Runs "Use: assign <bug id> <username>"
    def test_assign_wrong_words(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("assign 3")

    # Runs the return for assign
    def test_assign(self):
        result = CommandParser.parse_command("assign 3 sam")
        self.assertEqual(result["username"], "sam")

    # Runs "Use: view <bug id>"
    def test_view_wrong_words(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view 3 4")

    # Runs the return for view
    def test_view(self):
        result = CommandParser.parse_command("view 12")
        self.assertEqual(result, {"command": "view", "bug_id": 12})


if __name__ == "__main__":
    unittest.main()
