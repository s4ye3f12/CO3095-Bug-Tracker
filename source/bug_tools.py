class BugTools:
    """User stories US35, US37, US38 and US39."""

    @staticmethod
    def set_private(bugs, user, bug_id, make_private, reason):
        """US35 - As a project manager, I want to label bugs as private so
        that sensitive issues aren't visible to everyone."""
        pass

    @staticmethod
    def can_access_bug(bug, user, action):
        """US35 - Check if a user can view or comment on a bug."""
        pass

    @staticmethod
    def manage_tag(bug, user, action, tag):
        """US37 - As a team member, I want to tag bugs so that I can group
        them in my own way."""
        if user is None or not user.active:
            raise ValueError("You must be logged in")
        if bug.status == "Closed":
            raise ValueError("You can't tag a closed bug")
        tag = tag.strip()

        if action == "add":
            if len(tag) < 2 or len(tag) > 20:
                raise ValueError("Tag must be 2 to 20 characters")
            if tag != tag.lower():
                raise ValueError("Tags must be lowercase")
            if tag in bug.tags:
                raise ValueError("The bug already has this tag")
            if len(bug.tags) >= 5:
                raise ValueError("A bug can have at most 5 tags")
            bug.tags.append(tag)

        elif action == "remove":
            if tag not in bug.tags:
                raise ValueError("The bug does not have this tag")
            bug.tags.remove(tag)

        else:
            raise ValueError("Action must be add or remove")

        return bug.tags

    @staticmethod
    def verify_bug(bug, user, result, notes):
        """US38 - As a tester, I want to verify a resolved bug before it's
        closed so that no fix goes unchecked."""
        pass

    @staticmethod
    def merge_bugs(bugs, user, duplicate_id, original_id):
        """US39 - As a project manager, I want to merge duplicate bugs so
        that information isn't split across records."""
        pass