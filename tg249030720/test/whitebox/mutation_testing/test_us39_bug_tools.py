#  This file was automatically generated using Pynguin.
# US39 - Merge duplicate bugs
# White-box technique: Mutation Testing

import pytest
import sys
import source.bug_tools

bug_tools_ = sys.modules["source.bug_tools"]


def test_0():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())


def test_1():
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]


def test_2():
    bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]


def test_3():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_0,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_0,
    )


def test_4():
    var_0 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_1, user={}, result=var_1, notes=var_0)


def test_5():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_2, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_2,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_2,
    )
    bug_tools_.BugTools()
    var_6 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_7 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_7, user={}, result=var_7, notes=var_6)
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    bug_tools_.BugTools()


def test_6():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_3 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_3, user={}, result=var_3, notes=var_2)
    var_5 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_5, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_5,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_5,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()


def test_7():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_2, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_2,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_2,
    )
    bug_tools_.BugTools()


def test_8():
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_1, user=(-969.51, 64.72), action=set())
    var_3 = bool
    var_4 = bug_tools_.BugTools.can_access_bug(
        bug=var_3, user=(-969.51, 64.72), action=set()
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_3,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_3,
    )
    bug_tools_.BugTools()
    var_7 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_7, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_7,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_7,
    )
    var_10 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_11 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_11, user={}, result=var_11, notes=var_10)
    bug_tools_.BugTools()
    var_14 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_14, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.manage_tag(bug=(-3132,), user=var_10, action=[], tag=var_4)


def test_9():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_2, user=(-969.51, 64.72), action=set())
    var_4 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_4, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_4,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_4,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()


def test_10():
    var_0 = set
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t", user=var_0, action=var_0, tag="[A-Za-z0-9_-]+"
    )


def test_11():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bool
    var_3 = bug_tools_.BugTools.can_access_bug(
        bug=var_2, user=(-969.51, 64.72), action=set()
    )
    var_4 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_4, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_4,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_4,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    bug_tools_.BugTools.manage_tag(bug=var_0, user=[], action=var_3, tag=[])


def test_12():
    var_0 = set
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t", user=var_0, action=var_0, tag="[A-Za-z0-9_-]+"
    )
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    bug_tools_.BugTools()
    var_4 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_4, user=(-969.51, 64.72), action=set())
    var_6 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_6, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_6,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_6,
    )
    bug_tools_.BugTools()
    var_10 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_10, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_10,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_10,
    )
    bug_tools_.BugTools.verify_bug(
        bug="File size does not match the supplied contentActive version requiredUS16 - As a tester, I want to link bugs as duplicates, blocking or\n        related so that dependencies are visible and circular links are\n        prevented.",
        user=var_0,
        result=set(),
        notes=True,
    )


def test_13():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_2, user=(-969.51, 64.72), action=set())
    var_4 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_4, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_4,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_4,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()
    var_9 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_9, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_9,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_9,
    )
    var_12 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_12, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools()
    var_15 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_16 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_16, user={}, result=var_16, notes=var_15)
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    bug_tools_.BugTools.manage_tag(
        bug=var_9,
        user="is past its deadline@ is not a valid date@Bulk edit@Enter an alias",
        action={-770.74},
        tag=None,
    )


def test_14():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_3 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_3, user={}, result=var_3, notes=var_2)
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_6 = set
    bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t", user=var_6, action=var_6, tag="[A-Za-z0-9_-]+"
    )
    bug_tools_.BugTools()
    var_9 = bool
    var_10 = bug_tools_.BugTools.can_access_bug(
        bug=var_9, user=(-969.51, 64.72), action=set()
    )
    var_11 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_11, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_11,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_11,
    )
    bug_tools_.BugTools()
    var_15 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_15, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_15,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_15,
    )
    bug_tools_.BugTools.verify_bug(bug=var_6, user=(), result=var_9, notes=var_10)


def test_15():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_2, user=(-969.51, 64.72), action=set())
    var_4 = bug_tools_.BugTools.verify_bug(
        bug=var_2,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_2,
    )
    bug_tools_.BugTools()
    var_6 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_6, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_6,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_6,
    )
    var_9 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_9, user=(-969.51, 64.72), action=set())
    var_11 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_11, user=(-969.51, 64.72), action=set())
    var_13 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_13, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_13,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_13,
    )
    bug_tools_.BugTools()
    var_17 = bug_tools_.BugTools()
    var_18 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_18, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.set_private(
        bugs=var_6, user=var_4, bug_id={}, make_private=None, reason=var_17
    )


def test_16():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    bug_tools_.BugTools()
    var_4 = set
    bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t", user=var_4, action=var_4, tag="[A-Za-z0-9_-]+"
    )
    var_6 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_6, user=(-969.51, 64.72), action=set())
    var_8 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_8, user=(-969.51, 64.72), action=set())
    var_10 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_10, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_10,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_10,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()
    var_15 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_15, user=(-969.51, 64.72), action=set())
    var_17 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_17, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_17,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_17,
    )
    bug_tools_.BugTools()
    var_21 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_21, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_21,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_21,
    )
    var_24 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_25 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_25, user={}, result=var_25, notes=var_24)
    bug_tools_.BugTools()


def test_17():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_2, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_2,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_2,
    )
    var_5 = bug_tools_.BugTools()
    bug_tools_.BugTools()
    var_7 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_8 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_8, user={}, result=var_8, notes=var_7)
    var_10 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_10, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_13 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_13, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_13,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_13,
    )
    var_16 = set
    bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t",
        user=var_16,
        action=var_16,
        tag="[A-Za-z0-9_-]+",
    )
    var_18 = bool
    var_19 = bug_tools_.BugTools.can_access_bug(
        bug=var_18, user=(-969.51, 64.72), action=set()
    )
    var_20 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_20, user=(-969.51, 64.72), action=set())
    var_22 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_22, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_22,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_22,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()
    var_27 = lambda *args, **kwargs: 'D1s*@k[" Z(E{a'
    var_5.set_private(
        bugs=var_27, user=var_19, bug_id=var_16, make_private=-3131, reason={}
    )


def test_18():
    var_0 = str
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(bug=var_0, user={}, action=var_0, tag=[])


def test_19():
    var_0 = str
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(bug=var_0, user={}, action=var_0, tag=[])
    var_2 = set
    bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t", user=var_2, action=var_2, tag="[A-Za-z0-9_-]+"
    )
    var_4 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_4, user=(-969.51, 64.72), action=set())
    var_6 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_6, user=(-969.51, 64.72), action=set())
    var_8 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_8, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_8,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_8,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()
    var_13 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_13, user=(-969.51, 64.72), action=set())
    var_15 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_16 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_16, user={}, result=var_16, notes=var_15)
    var_18 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_18, user=(-969.51, 64.72), action=set())
    var_20 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_20, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_20,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_20,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    bug_tools_.BugTools()


def test_20():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = str
    bug_tools_.BugTools.manage_tag(bug=var_2, user={}, action=var_2, tag=[])
    var_4 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_4, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_4,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_4,
    )
    var_7 = set
    bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t", user=var_7, action=var_7, tag="[A-Za-z0-9_-]+"
    )
    bug_tools_.BugTools()
    var_10 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_11 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_11, user={}, result=var_11, notes=var_10)


def test_21():
    var_0 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_1, user={}, result=var_1, notes=var_0)
    var_3 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_3, user=(-969.51, 64.72), action=set())
    var_5 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_5, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_5,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_5,
    )
    var_8 = bug_tools_.BugTools()
    var_9 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_9, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_9,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_9,
    )
    var_12 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_12, user=(-969.51, 64.72), action=set())
    var_14 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_14, user=(-969.51, 64.72), action=set())
    var_16 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_16, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_16,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_16,
    )
    bug_tools_.BugTools()
    var_20 = bug_tools_.BugTools()
    var_21 = repr
    var_22 = object
    var_20.manage_tag(bug="&l8[>", user=var_21, action=var_8, tag=var_22)


def test_22():
    bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_1, user=(-969.51, 64.72), action=set())
    var_3 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_3, user=(-969.51, 64.72), action=set())
    var_5 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_5, user=(-969.51, 64.72), action=set())
    var_7 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_7, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_7,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_7,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()
    var_12 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_13 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_13, user={}, result=var_13, notes=var_12)
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_16 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_16, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_16,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_16,
    )


def test_23():
    var_0 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_1, user={}, result=var_1, notes=var_0)
    var_3 = set
    bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t", user=var_3, action=var_3, tag="[A-Za-z0-9_-]+"
    )
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_6 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_6, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_6,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_6,
    )
    bug_tools_.BugTools.verify_bug(
        bug="Select bugs from one project,.backup,content_b64",
        user=var_1,
        result=[
            30,
            " list is emptywProject not foundwReproduction attempt recordedwUS37 - As a team member, I want to tag bugs so that I can group\n        them in my own way.",
            -2704.11,
        ],
        notes=[],
    )


def test_24():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_2, user=(-969.51, 64.72), action=set())
    var_4 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_4, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_4,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_4,
    )
    var_7 = bug_tools_.BugTools()
    bug_tools_.BugTools()
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    bug_tools_.BugTools()
    var_7.manage_tag(
        bug=[-1, True], user=var_0, action=True, tag=complex(3487.004, 4475.43713)
    )


@pytest.mark.xfail(strict=True)
def test_25():
    bug_tools_.BugTools.merge_bugs(
        bugs=complex(103.6459, -2840.78),
        user=2,
        duplicate_id={
            " is already a duplicate of another bug": True,
            "US19 - As a scrum master, I want to add bugs to a sprint only if\n        there is enough capacity so that a sprint is not overloaded.": 0,
        },
        original_id=916,
    )


@pytest.mark.xfail(strict=True)
def test_26():
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools()
    var_2 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_2, user=(-969.51, 64.72), action=set())
    var_4 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_4, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_4,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_4,
    )
    bug_tools_.BugTools.merge_bugs(
        bugs=-823.47, user=var_2, duplicate_id=var_4, original_id=()
    )


def test_27():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_2, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_2,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_2,
    )
    bug_tools_.BugTools()


@pytest.mark.xfail(strict=True)
def test_28():
    bug_tools_.BugTools.merge_bugs(
        bugs=complex(-664.0, 1341.2432),
        user=(365.09,),
        duplicate_id=2,
        original_id=None,
    )


def test_29():
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = str
    bug_tools_.BugTools.manage_tag(bug=var_1, user=var_1, action=var_1, tag=var_1)


@pytest.mark.xfail(strict=True)
def test_30():
    bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_2 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_3 = tuple
    var_4 = bug_tools_.BugTools.verify_bug(
        bug=var_3, user={}, result=var_3, notes=var_2
    )
    bug_tools_.BugTools.merge_bugs(
        bugs=var_4, user=-2759, duplicate_id=var_1, original_id=None
    )


def test_31():
    var_0 = bug_tools_.BugTools
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(bug=None, user=set(), action=False, tag=var_0)


@pytest.mark.xfail(strict=True)
def test_32():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bool
    var_3 = bug_tools_.BugTools.can_access_bug(
        bug=var_2, user=(-969.51, 64.72), action=set()
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_2,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_2,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()
    var_7 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_7, user=(-969.51, 64.72), action=set())
    var_9 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_10 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_10, user={}, result=var_10, notes=var_9)
    bug_tools_.BugTools.merge_bugs(
        bugs=var_3, user=b"|A", duplicate_id={}, original_id=["dR"]
    )


@pytest.mark.xfail(strict=True)
def test_33():
    var_0 = set
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t", user=var_0, action=var_0, tag="[A-Za-z0-9_-]+"
    )
    var_2 = bool
    var_3 = bug_tools_.BugTools.can_access_bug(
        bug=var_2, user=(-969.51, 64.72), action=set()
    )
    var_4 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_4, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_4,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_4,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools.merge_bugs(
        bugs=var_3, user=var_4, duplicate_id=30, original_id=var_2
    )


def test_34():
    var_0 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_1, user={}, result=var_1, notes=var_0)
    bug_tools_.BugTools()
    var_4 = set
    bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t", user=var_4, action=var_4, tag="[A-Za-z0-9_-]+"
    )
    var_6 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_6, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_6,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_6,
    )


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = set
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t", user=var_0, action=var_0, tag="[A-Za-z0-9_-]+"
    )
    var_2 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_3 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_3, user={}, result=var_3, notes=var_2)
    var_5 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_5, user=(-969.51, 64.72), action=set())
    var_7 = bool
    var_8 = bug_tools_.BugTools.can_access_bug(
        bug=var_7, user=(-969.51, 64.72), action=set()
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_7,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_7,
    )
    var_10 = bug_tools_.BugTools()
    var_11 = bug_tools_.BugTools()
    var_12 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_12, user=(-969.51, 64.72), action=set())
    var_14 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_14, user=(-969.51, 64.72), action=set())
    var_16 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_16, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_16,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_16,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()
    var_21 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_21, user=(-969.51, 64.72), action=set())
    var_23 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_23, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_23,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_23,
    )
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_10.merge_bugs(
        bugs=var_8,
        user=var_11,
        duplicate_id={"Active developer required": False},
        original_id=var_21,
    )


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = set
    bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t", user=var_2, action=var_2, tag="[A-Za-z0-9_-]+"
    )
    bug_tools_.BugTools()
    var_5 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_6 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_6, user={}, result=var_6, notes=var_5)
    var_8 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_9 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_9, user=(-969.51, 64.72), action=set())
    var_11 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_11, user=(-969.51, 64.72), action=set())
    var_13 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_13, user=(-969.51, 64.72), action=set())
    var_15 = bug_tools_.BugTools.verify_bug(
        bug=var_13,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_13,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()
    bug_tools_.BugTools.merge_bugs(
        bugs=var_15, user=var_0, duplicate_id=var_8, original_id=-3983.96
    )


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = bool
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.can_access_bug(bug=var_0, user=(-969.51, 64.72), action=set())
    var_2 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_2, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_2,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_2,
    )
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_6 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_6, user=(-969.51, 64.72), action=set())
    var_8 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_8, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_8,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_8,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()
    var_13 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_14 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_14, user={}, result=var_14, notes=var_13)
    var_16 = bug_tools_.BugTools
    bug_tools_.BugTools.merge_bugs(
        bugs=complex(-1670.15484, -570.3),
        user=[-36.2, False],
        duplicate_id=b"\xa8Y\xf7\x18n\xe5o>xa9\xeae=\xa5{e\xeb\x94",
        original_id=var_16,
    )


def test_38():
    var_0 = set
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = bug_tools_.BugTools.manage_tag(
        bug=b"^\xb0\x06\xee\x9a;\xdb$/t", user=var_0, action=var_0, tag="[A-Za-z0-9_-]+"
    )
    var_2 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_2, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_2,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_2,
    )
    bug_tools_.BugTools()
    var_6 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_6, user=(-969.51, 64.72), action=set())
    var_8 = bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_9 = tuple
    bug_tools_.BugTools.verify_bug(bug=var_9, user={}, result=var_9, notes=var_8)
    var_11 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_11, user=(-969.51, 64.72), action=set())
    var_13 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_13, user=(-969.51, 64.72), action=set())
    var_15 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_15, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_15,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_15,
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools()
    bug_tools_.BugTools.can_access_bug(
        bug={
            "assign bug": 1303.92,
            "Your role cannot link bugs": 4567.39,
            "Your role cannot assign bugs": 3,
        },
        user={},
        action=-107,
    )
    var_21 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_21, user=(-969.51, 64.72), action=set())
    var_23 = bool
    bug_tools_.BugTools.can_access_bug(bug=var_23, user=(-969.51, 64.72), action=set())
    bug_tools_.BugTools.verify_bug(
        bug=var_23,
        user=complex(-3273.0, 429.0),
        result=b"Yo.\x0f\x80w\n\x98\x19\xb3",
        notes=var_23,
    )
    bug_tools_.BugTools()
    var_27 = str
    bug_tools_.BugTools.manage_tag(bug=var_27, user={}, action=var_27, tag=[])
    bug_tools_.BugTools.set_private(
        bugs="Bug does not existreventrAn active, unlocked account is required",
        user=var_27,
        bug_id=var_1,
        make_private=var_21,
        reason=var_6,
    )
