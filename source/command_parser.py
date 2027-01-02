COMMANDS = ["help", "exit", "view", "close", "assign"]


class CommandParser:
    """User story US40"""

    @staticmethod
    def parse_command(text):
        """US40 - As a team member, I want to type short commands so that
        I can use the system quickly without menus."""
        if text is None or text.strip() == "":
            raise ValueError("Please type a command")
        parts = text.strip().lower().split()
        command = parts[0]
        args = parts[1:]
        if command not in COMMANDS:
            raise ValueError("Unknown command, type help for a list")

        if command == "help" or command == "exit":
            if len(args) != 0:
                raise ValueError("This command doesn't take anything else")
            return {"command": command}

        if len(args) == 0:
            raise ValueError("Please give a bug ID")
        if not args[0].isdigit() or int(args[0]) == 0:
            raise ValueError("Bug ID must be a positive number")
        bug_id = int(args[0])

        if command == "assign":
            if len(args) != 2:
                raise ValueError("Use: assign <bug id> <username>")
            return {"command": command, "bug_id": bug_id, "username": args[1]}

        if len(args) != 1:
            raise ValueError("Use: " + command + " <bug id>")
        return {"command": command, "bug_id": bug_id}