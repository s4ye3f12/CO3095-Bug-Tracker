# US40 - Short commands
# White-box technique: Symbolic Execution

import unittest

from source.command_parser import CommandParser


class TestCommandParserSymbolic(unittest.TestCase):

    # Path 1: no text
    def test_path_1(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("")

    # Path 2: text AND unknown command
    def test_path_2(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("delete 3")

    # Path 3: help or exit AND extra words
    def test_path_3(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("help me")

    # Path 4: help or exit AND no extra words
    def test_path_4(self):
        result = CommandParser.parse_command("help")
        self.assertEqual(result, {"command": "help"})

    # Path 5: view, close or assign AND no bug ID
    def test_path_5(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view")

    # Path 6: bug ID given AND not a positive number
    def test_path_6(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view abc")

    # Path 7: good ID AND assign AND wrong number of words
    def test_path_7(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("assign 3")

    # Path 8: good ID AND assign AND right number of words
    def test_path_8(self):
        result = CommandParser.parse_command("assign 3 sam")
        self.assertEqual(result["username"], "sam")

    # Path 9: good ID AND view or close AND wrong number of words
    def test_path_9(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view 3 4")

    # Path 10: good ID AND view or close AND right number of words
    def test_path_10(self):
        result = CommandParser.parse_command("view 12")
        self.assertEqual(result, {"command": "view", "bug_id": 12})


if __name__ == "__main__":
    unittest.main()
