from source.models import Project

MANAGER_ROLES = ["project manager", "admin"]
OPEN_STATUSES = ["Open", "In Progress", "Reopened"]


class ProjectManager:

    @staticmethod
    def create_project(projects, user, name):
        """US33 - As a project manager, I want to create projects and
        components so that bugs are organised by system area."""
        if user.role not in MANAGER_ROLES:
            raise ValueError("Only project managers can create projects")
        name = name.strip()
        if len(name) < 5 or len(name) > 40:
            raise ValueError("Project name must be 5 to 40 characters")
        # project names must be unique (ignoring capital letters)
        for existing_name in projects:
            if existing_name.lower() == name.lower():
                raise ValueError("A project with this name already exists")

        project = Project(name, user.username)
        projects[name] = project
        return project

    @staticmethod
    def manage_component(projects, bugs, user, project_name, action,
                         component):
        """US33 - Add or delete a component in a project."""
        if user.role not in MANAGER_ROLES:
            raise ValueError("Only project managers can change components")
        if project_name not in projects:
            raise ValueError("Project not found")
        project = projects[project_name]

        if user.role != "admin" and user.username not in project.managers:
            raise ValueError("You are not a manager of this project")

        component = component.strip()
        if component == "":
            raise ValueError("Component name cannot be empty")

        if action == "add":
            if component in project.components:
                raise ValueError("This component already exists")
            project.components.append(component)

        elif action == "delete":
            if component not in project.components:
                raise ValueError("Component not found")
            if len(project.components) == 1:
                raise ValueError("A project must keep at least one component")

            for bug in bugs.values():
                if bug.project == project_name and bug.component == component:
                    if bug.status in OPEN_STATUSES:
                        raise ValueError("This component still has open bugs")
            project.components.remove(component)

        else:
            raise ValueError("Action must be add or delete")

        return project.components