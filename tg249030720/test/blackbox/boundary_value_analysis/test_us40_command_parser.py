# US40 - Short commands
# Black-box technique: Boundary Value Analysis

import unittest

from source.command_parser import CommandParser


class TestCommandParserBoundaryValues(unittest.TestCase):

    # Bug ID 0: just below the smallest valid ID
    def test_id_0(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view 0")

    # Bug ID 1: the smallest valid ID
    def test_id_1(self):
        result = CommandParser.parse_command("view 1")
        self.assertEqual(result["bug_id"], 1)

    # Bug ID 2: just above the smallest valid ID
    def test_id_2(self):
        result = CommandParser.parse_command("view 2")
        self.assertEqual(result["bug_id"], 2)

    # assign with 1 word after it: one too few
    def test_assign_1_word(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("assign 3")

    # assign with 2 words after it: exactly right
    def test_assign_2_words(self):
        result = CommandParser.parse_command("assign 3 sam")
        self.assertEqual(result["username"], "sam")

    # assign with 3 words after it: one too much
    def test_assign_3_words(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("assign 3 sam tan")


if __name__ == "__main__":
    unittest.main()
