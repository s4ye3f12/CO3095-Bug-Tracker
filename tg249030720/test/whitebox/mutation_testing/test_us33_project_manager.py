#  This file was automatically generated using Pynguin.
# US33 - Manage projects and components
# White-box technique: Mutation Testing

import pytest
import sys
import source.project_manager

project_manager_ = sys.modules["source.project_manager"]


def test_0():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]


def test_1():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()


def test_2():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


def test_3():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


def test_4():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


def test_5():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


def test_6():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


@pytest.mark.xfail(strict=True)
def test_7():
    project_manager_.ProjectManager.manage_component(
        projects=(530.57, "This component still has open bugs"),
        bugs=b"\xe0&\xec\t\xd7",
        user=None,
        project_name=[
            False,
            'R-zV"[?`JaF;e!.=Go',
            "ReopenedOpenUS39 - As a project manager, I want to merge duplicate bugs so\n        that information isn't split across records.",
        ],
        action={},
        component="Resolved",
    )


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = abs
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager.manage_component(
        projects=-1708.02,
        bugs=var_0,
        user=var_0,
        project_name=-451.03,
        action=False,
        component=var_0,
    )


def test_9():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]


def test_10():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


@pytest.mark.xfail(strict=True)
def test_11():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    var_1 = project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    var_4 = project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    var_6 = project_manager_.ProjectManager()
    var_7 = float
    project_manager_.ProjectManager.manage_component(
        projects=var_4,
        bugs=var_7,
        user=var_1,
        project_name=var_4,
        action=-1298,
        component=var_6,
    )


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    var_1 = lambda *args, **kwargs: 1946
    var_2 = list
    project_manager_.ProjectManager.manage_component(
        projects=var_1,
        bugs=var_1,
        user=var_2,
        project_name=var_0,
        action=var_2,
        component=set(),
    )


def test_13():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


def test_14():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


@pytest.mark.xfail(strict=True)
def test_15():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    var_11 = project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    var_13 = bytes
    project_manager_.ProjectManager.manage_component(
        projects=b"|A",
        bugs={},
        user=["dR"],
        project_name=var_13,
        action=[415.33],
        component=var_11,
    )


@pytest.mark.xfail(strict=True)
def test_16():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    var_1 = lambda *args, **kwargs: []
    project_manager_.ProjectManager.create_project(
        projects=False, user=var_1, name=var_1
    )


@pytest.mark.xfail(strict=True)
def test_17():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    var_6 = project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    var_10 = bytes
    project_manager_.ProjectManager.create_project(
        projects=var_10, user=complex(-551.93, 304.0), name=var_6
    )


@pytest.mark.xfail(strict=True)
def test_18():
    project_manager_.ProjectManager.create_project(
        projects=set(), user=complex(-441.47, 2580.1920337), name=[]
    )


@pytest.mark.xfail(strict=True)
def test_19():
    project_manager_.ProjectManager.manage_component(
        projects={
            "high": 0,
            "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.": True,
        },
        bugs=[],
        user={
            "US40 - As a team member, I want to type short commands so that\n        I can use the system quickly without menus.": True
        },
        project_name={
            "US40 - As a team member, I want to type short commands so that\n        I can use the system quickly without menus.": -224.83
        },
        action=b"g\xbd\xc7\xe7\xc9GJq_\x91\xa0#(\x1f\xb2\x1eaf",
        component=complex(1077.2175, -1409.184414),
    )


@pytest.mark.xfail(strict=True)
def test_20():
    project_manager_.ProjectManager.create_project(
        projects=b"\xdf\xa3\xb3J\xba\xe6:$\xc0",
        user=[],
        name=[1839.09, "Project name must be 5 to 40 characters", False],
    )


@pytest.mark.xfail(strict=True)
def test_21():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    var_5 = project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    var_11 = abs
    project_manager_.ProjectManager.create_project(
        projects=-685.67, user=var_5, name=var_11
    )


def test_22():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


def test_23():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


def test_24():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


def test_25():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


@pytest.mark.xfail(strict=True)
def test_26():
    project_manager_.ProjectManager.create_project(
        projects=b"\xb40\xd2Q\xc9Jb\xf1\x0f5\tP\xb9", user={}, name={}
    )


@pytest.mark.xfail(strict=True)
def test_27():
    var_0 = lambda *args, **kwargs: 812
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager.create_project(projects=var_0, user=[], name=var_0)


@pytest.mark.xfail(strict=True)
def test_28():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    var_1 = project_manager_.ProjectManager()
    var_2 = project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    var_7 = project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    var_11 = complex
    project_manager_.ProjectManager.manage_component(
        projects=var_1,
        bugs=var_2,
        user=var_11,
        project_name=[-1700, "General", -1929],
        action=var_7,
        component={False},
    )


@pytest.mark.xfail(strict=True)
def test_29():
    project_manager_.ProjectManager.create_project(
        projects=True, user=("wqe+Gv.]}'^J", "\t1-6+jIKB="), name=[44]
    )


@pytest.mark.xfail(strict=True)
def test_30():
    var_0 = abs
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager.create_project(
        projects=var_0, user=None, name="DA1S\x0c|zx"
    )


@pytest.mark.xfail(strict=True)
def test_31():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    var_2 = project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    var_6 = lambda *args, **kwargs: True
    project_manager_.ProjectManager.manage_component(
        projects=complex(-1959.0848767, -2110.0),
        bugs=complex(738.530804, -367.593),
        user=b"p\xec\x10\xedm\xa2",
        project_name=var_2,
        action=None,
        component=var_6,
    )


def test_32():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()


def test_33():
    project_manager_.ProjectManager()
    assert project_manager_.MANAGER_ROLES == ["project manager", "admin"]
    assert project_manager_.OPEN_STATUSES == ["Open", "In Progress", "Reopened"]
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
    project_manager_.ProjectManager()
