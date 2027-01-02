# US40 - Short commands
# White-box technique: Concolic Testing

import unittest

from source.command_parser import CommandParser


class TestCommandParserConcolic(unittest.TestCase):

    # Run 1: starting input, view with a bug ID
    def test_run_1(self):
        result = CommandParser.parse_command("view 12")
        self.assertEqual(result, {"command": "view", "bug_id": 12})

    # Run 2: flip "right number of words", so there is an extra word
    def test_run_2(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view 12 4")

    # Run 3: flip "not assign", so the command is assign
    def test_run_3(self):
        result = CommandParser.parse_command("assign 12 sam")
        self.assertEqual(result["username"], "sam")

    # Run 4: flip "right number of words", so the username is missing
    def test_run_4(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("assign 12")

    # Run 5: flip "positive number", so the bug ID is letters
    def test_run_5(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view abc")

    # Run 6: flip "bug ID given", so there is no bug ID
    def test_run_6(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view")

    # Run 7: flip "not help or exit", so the command is help
    def test_run_7(self):
        result = CommandParser.parse_command("help")
        self.assertEqual(result, {"command": "help"})

    # Run 8: flip "no extra words", so help has a word after it
    def test_run_8(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("help me")

    # Run 9: flip "known command", so the command is unknown
    def test_run_9(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("delete 3")

    # Run 10: flip "text given", so the text is empty
    def test_run_10(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("")


if __name__ == "__main__":
    unittest.main()
