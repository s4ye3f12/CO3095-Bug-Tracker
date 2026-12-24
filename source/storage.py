import json

REQUIRED_KEYS = ["users", "projects", "bugs"]


class Storage:
    """User story US34."""

    @staticmethod
    def empty_data():
        # a new empty dataset
        return {"users": {}, "projects": {}, "bugs": {}}

    @staticmethod
    def make_backup(path, text):
        # to keep a copy of the old file before we replace it
        with open(path + ".backup", "w") as file:
            file.write(text)

    @staticmethod
    def save_data(data, path):
        """US34 - As a team member, I want my data saved and loaded
        automatically so that nothing is lost between sessions."""
        if not path.endswith(".json"):
            raise ValueError("The data file must be a .json file")
        if not isinstance(data, dict):
            raise ValueError("Data must be a dictionary")
        for key in REQUIRED_KEYS:
            if key not in data:
                raise ValueError("Data is missing " + key)


        with open(path, "w") as file:
            json.dump(data, file, indent=2, default=vars)
        return True

    @staticmethod
    def load_data(path):
        """US34 - Load the data file when the program starts.
        Returns the data and a message (None if there were no problems)."""
        if not path.endswith(".json"):
            raise ValueError("The data file must be a .json file")


        try:
            with open(path, "r") as file:
                text = file.read()
        except FileNotFoundError:
            data = Storage.empty_data()
            Storage.save_data(data, path)
            return data, "No data file found, a new one has been made"


        if text.strip() == "":
            data = Storage.empty_data()
            Storage.save_data(data, path)
            return data, "Data file was empty, starting with no data"


        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            Storage.make_backup(path, text)
            data = Storage.empty_data()
            Storage.save_data(data, path)
            return data, "Data file was damaged, a backup has been saved"


        if not isinstance(data, dict):
            Storage.make_backup(path, text)
            data = Storage.empty_data()
            Storage.save_data(data, path)
            return data, "Data file was in the wrong format, backup saved"


        missing = False
        for key in REQUIRED_KEYS:
            if key not in data or not isinstance(data[key], dict):
                data[key] = {}
                missing = True
        if missing:
            Storage.make_backup(path, text)
            Storage.save_data(data, path)
            return data, "Some parts of the data were missing and were added"

        return data, None