# US40 - Short commands
# White-box technique: Condition Testing

import unittest

from source.command_parser import CommandParser


class TestCommandParserConditionTesting(unittest.TestCase):

    # "text is None" True
    def test_text_none(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command(None)

    # "text is None" False, "text is empty" True
    def test_text_empty(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("   ")

    # "text is None" False, "text is empty" False
    def test_text_given(self):
        result = CommandParser.parse_command("help")
        self.assertEqual(result, {"command": "help"})

    # "is help" False, "is exit" True
    def test_exit(self):
        result = CommandParser.parse_command("exit")
        self.assertEqual(result, {"command": "exit"})

    # "is help" False, "is exit" False
    def test_view(self):
        result = CommandParser.parse_command("view 12")
        self.assertEqual(result, {"command": "view", "bug_id": 12})

    # "not a number" True
    def test_id_not_number(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view abc")

    # "not a number" False, "ID is 0" True
    def test_id_zero(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view 0")

    # "unknown command" True
    def test_unknown(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("delete 3")

    # "extra words" True
    def test_help_extra(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("help me")

    # "no bug ID" True
    def test_missing_id(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view")

    # "assign" True, "wrong words" True
    def test_assign_wrong(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("assign 3")

    # "assign" True, "wrong words" False
    def test_assign(self):
        result = CommandParser.parse_command("assign 3 sam")
        self.assertEqual(result["username"], "sam")

    # "wrong words" True for view
    def test_view_wrong(self):
        with self.assertRaises(ValueError):
            CommandParser.parse_command("view 3 4")


if __name__ == "__main__":
    unittest.main()
