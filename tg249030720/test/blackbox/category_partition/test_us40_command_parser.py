# US40 - Short commands
# Black-box technique: Category Partition

import unittest

from source.command_parser import CommandParser


class TestCommandParserCategoryPartition(unittest.TestCase):

    # Test frame 1 <error>, Text = empty
    def test_frame_1(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("")

    # Test frame 2 <error>, Command = unknown
    def test_frame_2(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("delete 3")

    # Test frame 3 <error>, Words after help or exit = some
    def test_frame_3(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("exit now")

    # Test frame 4 <error>, Bug ID = missing
    def test_frame_4(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("close")

    # Test frame 5 <error>, Bug ID = not a positive number
    def test_frame_5(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view abc")

    # Test frame 6 <error>, Number of words = wrong
    def test_frame_6(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view 3 4")

    # Test frame 7 <single>, Letters = has capitals
    def test_frame_7(self):
        result = CommandParser.parse_command("CLOSE 5")
        self.assertEqual(result, {"command": "close", "bug_id": 5})

    # Test frame 8, Text = given, Command = help or exit,
    # Words after help or exit = none, Letters = lowercase
    def test_frame_8(self):
        result = CommandParser.parse_command("exit")
        self.assertEqual(result, {"command": "exit"})

    # Test frame 9, Text = given, Command = view or close,
    # Bug ID = a positive number, Number of words = right,
    # Letters = lowercase
    def test_frame_9(self):
        result = CommandParser.parse_command("view 12")
        self.assertEqual(result, {"command": "view", "bug_id": 12})

    # Test frame 10, Text = given, Command = assign,
    # Bug ID = a positive number, Number of words = right,
    # Letters = lowercase
    def test_frame_10(self):
        result = CommandParser.parse_command("assign 3 sam")
        self.assertEqual(result["username"], "sam")


if __name__ == "__main__":
    unittest.main()
