from datetime import timedelta
class TeamEssentials:

    @staticmethod
    def auto_assign(bug, users, bugs):
        #US02: Giving a new bug to the next available developer

        if bug.status != "Open":
            raise ValueError("The bug is not open")

        free = []
        for user in users.values():
            if user.role == "developer" and user.active:
                free.append(user.username)
        if not free:
            raise ValueError("No available developers")

        bug.assignee = free[len(bugs) % len(free)]
        return bug.assignee

    @staticmethod
    def search_files(files, user, name="", kind=""):
        #US04: Filtering by name or type

        #validates if the search can be done
        if not user.active:
            raise ValueError("The associated account is not active")
        if name == "" and kind == "":
            raise ValueError("Enter a name or type")

        #finds the files that match
        found = []
        for file in files:
            match = name.lower() in file["name"].lower()
            if match and (kind == "" or kind == file["type"]):
                found.append(file["name"])
        return sorted(found)

    @staticmethod
    def add_meeting(meetings, title, start, gap, times):
        #US09: Scheduling meetings

        if title == "":
            raise ValueError("Title for a meeting is required")
        if times < 1 or times > 10:
            raise ValueError("You must choose between 1 and 10 meetings")

        #saves each meeting if the time is free
        saved = []
        for i in range(times):
            date = start + timedelta(days=gap * i)
            if date not in meetings:
                meetings[date] = title
                saved.append(date)
        return saved