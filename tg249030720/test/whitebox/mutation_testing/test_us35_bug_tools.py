#  This file was automatically generated using Pynguin.
# US35 - Private bugs
# White-box technique: Mutation Testing

import pytest
import sys
import source.bug_tools

bug_tools_ = sys.modules["source.bug_tools"]


def test_0():
    var_0 = lambda *args, **kwargs: True
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_0, original_id=var_0
    )


def test_1():
    bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]


def test_2():
    var_0 = lambda *args, **kwargs: True
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_0, original_id=var_0
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_1, user=complex(-69.5185944, 1198.0), result=var_1, notes=[]
    )


def test_3():
    var_0 = float
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_0,
        notes=var_0,
    )


def test_4():
    var_0 = float
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_0,
        notes=var_0,
    )
    var_2 = lambda *args, **kwargs: True
    var_3 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_2, original_id=var_2
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_3, user=complex(-69.5185944, 1198.0), result=var_3, notes=[]
    )
    var_5 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_5, original_id=var_5
    )
    bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_0, tag=var_2)


def test_5():
    var_0 = bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(bug=var_0, user=[0], action=var_0, tag=[])


def test_6():
    var_0 = lambda *args, **kwargs: True
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_0, original_id=var_0
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_1, user=complex(-69.5185944, 1198.0), result=var_1, notes=[]
    )
    var_3 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_3, original_id=var_3
    )
    var_5 = bug_tools_.BugTools()
    bug_tools_.BugTools.manage_tag(bug=var_5, user=[0], action=var_5, tag=[])
    var_7 = float
    var_8 = bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_7,
        notes=var_7,
    )
    var_9 = lambda *args, **kwargs: True
    var_10 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_9, original_id=var_9
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_10, user=complex(-69.5185944, 1198.0), result=var_10, notes=[]
    )
    var_12 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_12, original_id=var_12
    )
    bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_7, tag=var_9)
    var_15 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_15,
        notes=var_15,
    )
    bug_tools_.BugTools.manage_tag(bug=False, user=var_3, action=var_7, tag=var_8)


def test_7():
    var_0 = float
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_0,
        notes=var_0,
    )
    var_2 = lambda *args, **kwargs: True
    var_3 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_2, original_id=var_2
    )
    var_4 = bug_tools_.BugTools.verify_bug(
        bug=var_3, user=complex(-69.5185944, 1198.0), result=var_3, notes=[]
    )
    bug_tools_.BugTools.manage_tag(
        bug=797, user=b"\x8cj\xbd\xed$\x97lL\xa3Z", action=var_2, tag=var_4
    )


def test_8():
    var_0 = float
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_0,
        notes=var_0,
    )
    bug_tools_.BugTools()
    var_3 = lambda *args, **kwargs: True
    var_4 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_3, original_id=var_3
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_4, user=complex(-69.5185944, 1198.0), result=var_4, notes=[]
    )
    var_6 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_6,
        notes=var_6,
    )
    var_8 = lambda *args, **kwargs: True
    var_9 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_8, original_id=var_8
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_9, user=complex(-69.5185944, 1198.0), result=var_9, notes=[]
    )
    var_11 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_11, original_id=var_11
    )
    bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_6, tag=var_8)
    var_14 = bug_tools_.BugTools()
    bug_tools_.BugTools.manage_tag(bug=var_14, user=[0], action=var_14, tag=[])
    bug_tools_.BugTools.merge_bugs(
        bugs="user:.jpg:US40 - As a team member, I want to type short commands so that\n        I can use the system quickly without menus.",
        user=var_0,
        duplicate_id=var_6,
        original_id=var_8,
    )


def test_9():
    var_0 = bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(bug=var_0, user=[0], action=var_0, tag=[])
    bug_tools_.BugTools()
    var_3 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_3,
        notes=var_3,
    )
    var_5 = lambda *args, **kwargs: True
    var_6 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_5, original_id=var_5
    )
    var_7 = bug_tools_.BugTools.verify_bug(
        bug=var_6, user=complex(-69.5185944, 1198.0), result=var_6, notes=[]
    )
    bug_tools_.BugTools.manage_tag(
        bug=797, user=b"\x8cj\xbd\xed$\x97lL\xa3Z", action=var_5, tag=var_7
    )
    var_9 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_9,
        notes=var_9,
    )
    var_11 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_11, original_id=var_11
    )
    var_13 = lambda *args, **kwargs: True
    var_14 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_13, original_id=var_13
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_14, user=complex(-69.5185944, 1198.0), result=var_14, notes=[]
    )


def test_10():
    bug_tools_.BugTools.manage_tag(bug=[], user={}, action=None, tag=False)
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]


def test_11():
    bug_tools_.BugTools.manage_tag(bug=[], user={}, action=None, tag=False)
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_1, original_id=var_1
    )
    var_3 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_3,
        notes=var_3,
    )
    var_5 = lambda *args, **kwargs: True
    var_6 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_5, original_id=var_5
    )
    var_7 = bug_tools_.BugTools.verify_bug(
        bug=var_6, user=complex(-69.5185944, 1198.0), result=var_6, notes=[]
    )
    bug_tools_.BugTools.manage_tag(
        bug=797, user=b"\x8cj\xbd\xed$\x97lL\xa3Z", action=var_5, tag=var_7
    )
    var_9 = bug_tools_.BugTools()
    bug_tools_.BugTools.manage_tag(bug=var_9, user=[0], action=var_9, tag=[])
    bug_tools_.BugTools()
    var_12 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_12,
        notes=var_12,
    )
    var_14 = lambda *args, **kwargs: True
    var_15 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_14, original_id=var_14
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_15, user=complex(-69.5185944, 1198.0), result=var_15, notes=[]
    )
    var_17 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_17, original_id=var_17
    )
    var_19 = bug_tools_.BugTools.manage_tag(
        bug=(), user=None, action=var_12, tag=var_14
    )
    var_20 = lambda *args, **kwargs: True
    var_21 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_20, original_id=var_20
    )
    var_22 = bug_tools_.BugTools.verify_bug(
        bug=var_21, user=complex(-69.5185944, 1198.0), result=var_21, notes=[]
    )
    bug_tools_.BugTools.merge_bugs(
        bugs=var_20, user=1318.36, duplicate_id=var_22, original_id=var_19
    )


def test_12():
    var_0 = float
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_0,
        notes=var_0,
    )
    var_2 = lambda *args, **kwargs: True
    var_3 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_2, original_id=var_2
    )
    var_4 = bug_tools_.BugTools.verify_bug(
        bug=var_3, user=complex(-69.5185944, 1198.0), result=var_3, notes=[]
    )
    bug_tools_.BugTools.manage_tag(
        bug=797, user=b"\x8cj\xbd\xed$\x97lL\xa3Z", action=var_2, tag=var_4
    )
    var_6 = lambda *args, **kwargs: True
    var_7 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_6, original_id=var_6
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_7, user=complex(-69.5185944, 1198.0), result=var_7, notes=[]
    )
    bug_tools_.BugTools.manage_tag(bug=None, user=var_1, action=var_0, tag=-229.48)


def test_13():
    var_0 = bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(bug=var_0, user=[0], action=var_0, tag=[])
    var_2 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_2, original_id=var_2
    )
    bug_tools_.BugTools.merge_bugs(
        bugs=b"\x9ab\xc1oDOH\x03m\xc7\xfd\xd1\xb7G\xf2B\x89\x86",
        user=var_2,
        duplicate_id="US34 - As a team member, I want my data saved and loaded\n        automatically so that nothing is lost between sessions..US11 - As a tester, I want to submit a bug with title, description,\n        severity, priority, version, reproduction steps and validated\n        attachments so that developers receive complete, usable reports..Only project managers can change bug privacy.Title is required",
        original_id=complex(67.25225, -1667.38),
    )


def test_14():
    var_0 = bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(bug=var_0, user=[0], action=var_0, tag=[])
    bug_tools_.BugTools()
    var_3 = lambda *args, **kwargs: True
    var_4 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_3, original_id=var_3
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_4, user=complex(-69.5185944, 1198.0), result=var_4, notes=[]
    )
    var_6 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_6, original_id=var_6
    )
    var_8 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_8,
        notes=var_8,
    )
    var_10 = bug_tools_.BugTools()
    bug_tools_.BugTools.manage_tag(bug=var_10, user=[0], action=var_10, tag=[])
    var_12 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_12, original_id=var_12
    )
    bug_tools_.BugTools.merge_bugs(
        bugs=b"\x9ab\xc1oDOH\x03m\xc7\xfd\xd1\xb7G\xf2B\x89\x86",
        user=var_12,
        duplicate_id="US34 - As a team member, I want my data saved and loaded\n        automatically so that nothing is lost between sessions..US11 - As a tester, I want to submit a bug with title, description,\n        severity, priority, version, reproduction steps and validated\n        attachments so that developers receive complete, usable reports..Only project managers can change bug privacy.Title is required",
        original_id=complex(67.25225, -1667.38),
    )
    bug_tools_.BugTools.manage_tag(bug=[], user={}, action=None, tag=False)
    var_16 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_16,
        notes=var_16,
    )
    var_18 = lambda *args, **kwargs: True
    var_19 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_18, original_id=var_18
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_19, user=complex(-69.5185944, 1198.0), result=var_19, notes=[]
    )
    var_21 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_21, original_id=var_21
    )
    bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_16, tag=var_18)
    var_24 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_24,
        notes=var_24,
    )
    var_26 = lambda *args, **kwargs: True
    var_27 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_26, original_id=var_26
    )
    var_28 = bug_tools_.BugTools.verify_bug(
        bug=var_27, user=complex(-69.5185944, 1198.0), result=var_27, notes=[]
    )
    bug_tools_.BugTools.manage_tag(
        bug=797, user=b"\x8cj\xbd\xed$\x97lL\xa3Z", action=var_26, tag=var_28
    )


def test_15():
    var_0 = lambda *args, **kwargs: [-1727, -1524.3, 100]
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(
        bug=None, user=var_0, action=var_0, tag=complex(2252.105257, -543.4)
    )


def test_16():
    bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_1,
        notes=var_1,
    )
    bug_tools_.BugTools.manage_tag(bug=[], user={}, action=None, tag=False)
    var_4 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_4,
        notes=var_4,
    )
    var_6 = lambda *args, **kwargs: True
    var_7 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_6, original_id=var_6
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_7, user=complex(-69.5185944, 1198.0), result=var_7, notes=[]
    )
    var_9 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_9, original_id=var_9
    )
    bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_4, tag=var_6)
    var_12 = lambda *args, **kwargs: [-1727, -1524.3, 100]
    bug_tools_.BugTools.manage_tag(
        bug=None, user=var_12, action=var_12, tag=complex(2252.105257, -543.4)
    )
    bug_tools_.BugTools()


def test_17():
    var_0 = lambda *args, **kwargs: [-1727, -1524.3, 100]
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(
        bug=None, user=var_0, action=var_0, tag=complex(2252.105257, -543.4)
    )
    var_2 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_2,
        notes=var_2,
    )
    var_4 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_4, original_id=var_4
    )
    var_6 = bug_tools_.BugTools()
    bug_tools_.BugTools.manage_tag(bug=var_6, user=[0], action=var_6, tag=[])
    var_8 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_8, original_id=var_8
    )
    bug_tools_.BugTools.merge_bugs(
        bugs=b"\x9ab\xc1oDOH\x03m\xc7\xfd\xd1\xb7G\xf2B\x89\x86",
        user=var_8,
        duplicate_id="US34 - As a team member, I want my data saved and loaded\n        automatically so that nothing is lost between sessions..US11 - As a tester, I want to submit a bug with title, description,\n        severity, priority, version, reproduction steps and validated\n        attachments so that developers receive complete, usable reports..Only project managers can change bug privacy.Title is required",
        original_id=complex(67.25225, -1667.38),
    )
    var_11 = bug_tools_.BugTools()
    bug_tools_.BugTools.manage_tag(bug=var_11, user=[0], action=var_11, tag=[])
    bug_tools_.BugTools()


def test_18():
    var_0 = float
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_0,
        notes=var_0,
    )
    var_2 = lambda *args, **kwargs: True
    var_3 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_2, original_id=var_2
    )
    var_4 = bug_tools_.BugTools.verify_bug(
        bug=var_3, user=complex(-69.5185944, 1198.0), result=var_3, notes=[]
    )
    bug_tools_.BugTools.manage_tag(
        bug=797, user=b"\x8cj\xbd\xed$\x97lL\xa3Z", action=var_2, tag=var_4
    )
    var_6 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_6, original_id=var_6
    )
    var_8 = lambda *args, **kwargs: True
    var_9 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_8, original_id=var_8
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_9, user=complex(-69.5185944, 1198.0), result=var_9, notes=[]
    )
    bug_tools_.BugTools.manage_tag(bug=[], user={}, action=None, tag=False)
    bug_tools_.BugTools()


@pytest.mark.xfail(strict=True)
def test_19():
    var_0 = lambda *args, **kwargs: 3360
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.visible_bugs(bugs=-2711.3, user=var_0)


@pytest.mark.xfail(strict=True)
def test_20():
    var_0 = int
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.set_private(
        bugs=3973.05,
        user=var_0,
        bug_id=var_0,
        make_private=var_0,
        reason="Status is not valid",
    )


@pytest.mark.xfail(strict=True)
def test_21():
    bug_tools_.BugTools.visible_bugs(
        bugs={
            "Your role cannot assign bugs": -2865.27,
            "US40 - As a team member, I want to type short commands so that\n        I can use the system quickly without menus.": True,
            "No developer is available for this bug": 920,
        },
        user=672.41,
    )


@pytest.mark.xfail(strict=True)
def test_22():
    bug_tools_.BugTools.visible_bugs(bugs="[0-9]+\\.[0-9]+(\\.[0-9]+)?", user=[])


@pytest.mark.xfail(strict=True)
def test_23():
    var_0 = lambda *args, **kwargs: True
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.set_private(
        bugs=var_0,
        user=var_0,
        bug_id=var_0,
        make_private=complex(3581.149, 692.7),
        reason={-147.77},
    )


@pytest.mark.xfail(strict=True)
def test_24():
    bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_1, original_id=var_1
    )
    bug_tools_.BugTools.visible_bugs(bugs=set(), user=())


def test_25():
    var_0 = lambda *args, **kwargs: True
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_0, original_id=var_0
    )
    var_2 = lambda *args, **kwargs: True
    var_3 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_2, original_id=var_2
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_3, user=complex(-69.5185944, 1198.0), result=var_3, notes=[]
    )
    bug_tools_.BugTools.manage_tag(bug=var_2, user=var_2, action=var_0, tag=var_0)


@pytest.mark.xfail(strict=True)
def test_26():
    var_0 = float
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_0,
        notes=var_0,
    )
    var_2 = bug_tools_.BugTools()
    var_3 = lambda *args, **kwargs: True
    var_4 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_3, original_id=var_3
    )
    var_5 = bug_tools_.BugTools.verify_bug(
        bug=var_4, user=complex(-69.5185944, 1198.0), result=var_4, notes=[]
    )
    var_2.set_private(
        bugs=var_0,
        user=var_3,
        bug_id=var_4,
        make_private=b"\x95\xc6*n1[\x1d\x10\xd2",
        reason=var_5,
    )


@pytest.mark.xfail(strict=True)
def test_27():
    var_0 = lambda *args, **kwargs: True
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_0, original_id=var_0
    )
    bug_tools_.BugTools.visible_bugs(bugs=var_0, user=(-2202.11,))


def test_28():
    bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = bug_tools_.BugTools()
    bug_tools_.BugTools.manage_tag(bug=var_1, user=[0], action=var_1, tag=[])
    var_3 = lambda *args, **kwargs: True
    var_4 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_3, original_id=var_3
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_4, user=complex(-69.5185944, 1198.0), result=var_4, notes=[]
    )
    var_6 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_6,
        notes=var_6,
    )
    var_8 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_8,
        notes=var_8,
    )
    var_10 = lambda *args, **kwargs: True
    var_11 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_10, original_id=var_10
    )
    var_12 = bug_tools_.BugTools.verify_bug(
        bug=var_11, user=complex(-69.5185944, 1198.0), result=var_11, notes=[]
    )
    var_13 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_13, original_id=var_13
    )
    bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_8, tag=var_10)
    var_16 = bug_tools_.BugTools.can_access_bug(bug=var_11, user=var_12, action=var_3)
    assert var_16 is False


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = lambda *args, **kwargs: True
    var_2 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_1, original_id=var_1
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_2, user=complex(-69.5185944, 1198.0), result=var_2, notes=[]
    )
    var_4 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_4, original_id=var_4
    )
    var_6 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_6,
        notes=var_6,
    )
    var_8 = lambda *args, **kwargs: True
    var_9 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_8, original_id=var_8
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_9, user=complex(-69.5185944, 1198.0), result=var_9, notes=[]
    )
    var_11 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_11, original_id=var_11
    )
    var_13 = bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_6, tag=var_8)
    var_0.set_private(
        bugs=var_13, user=b"\t\xc8dq_\xc10", bug_id=True, make_private={}, reason=["dR"]
    )


@pytest.mark.xfail(strict=True)
def test_30():
    var_0 = lambda *args, **kwargs: True
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_0, original_id=var_0
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_1, user=complex(-69.5185944, 1198.0), result=var_1, notes=[]
    )
    var_3 = bug_tools_.BugTools()
    bug_tools_.BugTools.manage_tag(bug=var_3, user=[0], action=var_3, tag=[])
    var_5 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_5, original_id=var_5
    )
    var_7 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_7,
        notes=var_7,
    )
    var_9 = lambda *args, **kwargs: True
    var_10 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_9, original_id=var_9
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_10, user=complex(-69.5185944, 1198.0), result=var_10, notes=[]
    )
    var_12 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_12, original_id=var_12
    )
    bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_7, tag=var_9)
    bug_tools_.BugTools()
    var_16 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_16,
        notes=var_16,
    )
    var_3.can_access_bug(
        bug=None,
        user={"You can't change a closed bug": 1809.19},
        action="US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records. US34 - As a team member, I want my data saved and loaded\n        automatically so that nothing is lost between sessions. Severity is not valid Assigned to ",
    )


def test_31():
    var_0 = float
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_0,
        notes=var_0,
    )
    var_2 = lambda *args, **kwargs: True
    var_3 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_2, original_id=var_2
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_3, user=complex(-69.5185944, 1198.0), result=var_3, notes=[]
    )
    var_5 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_5, original_id=var_5
    )
    bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_0, tag=var_2)
    var_8 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_8,
        notes=var_8,
    )
    bug_tools_.BugTools()
    var_11 = lambda *args, **kwargs: True
    var_12 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_11, original_id=var_11
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_12, user=complex(-69.5185944, 1198.0), result=var_12, notes=[]
    )
    var_14 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_14,
        notes=var_14,
    )
    var_16 = lambda *args, **kwargs: True
    var_17 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_16, original_id=var_16
    )
    var_18 = bug_tools_.BugTools.verify_bug(
        bug=var_17, user=complex(-69.5185944, 1198.0), result=var_17, notes=[]
    )
    bug_tools_.BugTools.manage_tag(
        bug=797, user=b"\x8cj\xbd\xed$\x97lL\xa3Z", action=var_16, tag=var_18
    )
    var_20 = bug_tools_.BugTools()
    bug_tools_.BugTools.manage_tag(bug=var_20, user=[0], action=var_20, tag=[])
    var_20.merge_bugs(
        bugs=var_5,
        user=b"\x01\\\n\x1d\x9e\x00\xffE\xdf\xa3\xb3J\xba",
        duplicate_id=b"b+Tk\xa5\xe5\xafo%r\xee",
        original_id=var_16,
    )


def test_32():
    var_0 = lambda *args, **kwargs: True
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_0, original_id=var_0
    )
    bug_tools_.BugTools.manage_tag(bug=[], user={}, action=None, tag=False)
    var_3 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_3,
        notes=var_3,
    )
    var_5 = lambda *args, **kwargs: True
    var_6 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_5, original_id=var_5
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_6, user=complex(-69.5185944, 1198.0), result=var_6, notes=[]
    )
    var_8 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_8, original_id=var_8
    )
    bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_3, tag=var_5)
    bug_tools_.BugTools.manage_tag(
        bug=var_0,
        user={
            "Your role cannot move bugs to ": True,
            ".log": 296,
            "urgent": "Attachment type not allowed: US14 - As a project manager, I want each bug to have a\n        priority-based resolution deadline and be flagged when near or past it\n        so that overdue bugs do not go unnoticed.",
        },
        action=var_6,
        tag=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_33():
    var_0 = bug_tools_.BugTools.manage_tag(bug=[], user={}, action=None, tag=False)
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_1,
        notes=var_1,
    )
    var_3 = lambda *args, **kwargs: True
    var_4 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_3, original_id=var_3
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_4, user=complex(-69.5185944, 1198.0), result=var_4, notes=[]
    )
    var_6 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_6, original_id=var_6
    )
    bug_tools_.BugTools()
    bug_tools_.BugTools.set_private(
        bugs=var_0, user=var_3, bug_id=var_3, make_private=var_4, reason=True
    )


def test_34():
    var_0 = lambda *args, **kwargs: True
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_0, original_id=var_0
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_1, user=complex(-69.5185944, 1198.0), result=var_1, notes=[]
    )
    bug_tools_.BugTools()
    var_4 = float
    var_5 = bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_4,
        notes=var_4,
    )
    var_6 = bug_tools_.BugTools()
    bug_tools_.BugTools.manage_tag(bug=var_6, user=[0], action=var_6, tag=[])
    var_8 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_8,
        notes=var_8,
    )
    var_10 = lambda *args, **kwargs: True
    var_11 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_10, original_id=var_10
    )
    var_12 = bug_tools_.BugTools.verify_bug(
        bug=var_11, user=complex(-69.5185944, 1198.0), result=var_11, notes=[]
    )
    bug_tools_.BugTools.manage_tag(
        bug=797, user=b"\x8cj\xbd\xed$\x97lL\xa3Z", action=var_10, tag=var_12
    )
    var_14 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_14,
        notes=var_14,
    )
    var_16 = lambda *args, **kwargs: True
    var_17 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_16, original_id=var_16
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_17, user=complex(-69.5185944, 1198.0), result=var_17, notes=[]
    )
    var_19 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_19, original_id=var_19
    )
    bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_14, tag=var_16)
    var_6.manage_tag(
        bug=b"+\x00\x80#\x9f\xde\xa9\x83\xd7\xbb\xb3%\x14",
        user=var_5,
        action=var_19,
        tag=[
            2180,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.",
            507.59,
        ],
    )


def test_35():
    var_0 = bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(bug=var_0, user=[0], action=var_0, tag=[])
    var_2 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_2,
        notes=var_2,
    )
    var_4 = lambda *args, **kwargs: True
    var_5 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_4, original_id=var_4
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_5, user=complex(-69.5185944, 1198.0), result=var_5, notes=[]
    )
    bug_tools_.BugTools()
    var_8 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_8, original_id=var_8
    )
    bug_tools_.BugTools.manage_tag(bug=[], user={}, action=None, tag=False)
    var_11 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_11,
        notes=var_11,
    )
    var_13 = lambda *args, **kwargs: True
    var_14 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_13, original_id=var_13
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_14, user=complex(-69.5185944, 1198.0), result=var_14, notes=[]
    )
    var_16 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_16, original_id=var_16
    )
    bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_11, tag=var_13)
    var_19 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_19,
        notes=var_19,
    )
    var_21 = lambda *args, **kwargs: True
    var_22 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_21, original_id=var_21
    )
    var_23 = bug_tools_.BugTools.verify_bug(
        bug=var_22, user=complex(-69.5185944, 1198.0), result=var_22, notes=[]
    )
    bug_tools_.BugTools.manage_tag(
        bug=797, user=b"\x8cj\xbd\xed$\x97lL\xa3Z", action=var_21, tag=var_23
    )


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = lambda *args, **kwargs: True
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    var_1 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_0, original_id=var_0
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_1, user=complex(-69.5185944, 1198.0), result=var_1, notes=[]
    )
    var_3 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_3,
        notes=var_3,
    )
    var_5 = lambda *args, **kwargs: True
    var_6 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_5, original_id=var_5
    )
    var_7 = bug_tools_.BugTools.verify_bug(
        bug=var_6, user=complex(-69.5185944, 1198.0), result=var_6, notes=[]
    )
    var_8 = bug_tools_.BugTools.manage_tag(
        bug=797, user=b"\x8cj\xbd\xed$\x97lL\xa3Z", action=var_5, tag=var_7
    )
    var_9 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_9, original_id=var_9
    )
    var_11 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_11,
        notes=var_11,
    )
    var_13 = lambda *args, **kwargs: True
    var_14 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_13, original_id=var_13
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_14, user=complex(-69.5185944, 1198.0), result=var_14, notes=[]
    )
    var_16 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_16, original_id=var_16
    )
    bug_tools_.BugTools.manage_tag(bug=(), user=None, action=var_11, tag=var_13)
    bug_tools_.BugTools.can_access_bug(bug=var_5, user=var_9, action=var_8)


def test_37():
    var_0 = bug_tools_.BugTools()
    assert bug_tools_.MANAGER_ROLES == ["project manager", "admin"]
    bug_tools_.BugTools.manage_tag(bug=var_0, user=[0], action=var_0, tag=[])
    var_2 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_2, original_id=var_2
    )
    bug_tools_.BugTools.merge_bugs(
        bugs=b"\x9ab\xc1oDOH\x03m\xc7\xfd\xd1\xb7G\xf2B\x89\x86",
        user=var_2,
        duplicate_id="US34 - As a team member, I want my data saved and loaded\n        automatically so that nothing is lost between sessions..US11 - As a tester, I want to submit a bug with title, description,\n        severity, priority, version, reproduction steps and validated\n        attachments so that developers receive complete, usable reports..Only project managers can change bug privacy.Title is required",
        original_id=complex(67.25225, -1667.38),
    )
    var_5 = lambda *args, **kwargs: True
    var_6 = bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_5, original_id=var_5
    )
    bug_tools_.BugTools.verify_bug(
        bug=var_6, user=complex(-69.5185944, 1198.0), result=var_6, notes=[]
    )
    var_8 = bug_tools_.BugTools()
    bug_tools_.BugTools.manage_tag(bug=var_8, user=[0], action=var_8, tag=[])
    bug_tools_.BugTools.manage_tag(bug=[], user={}, action=None, tag=False)
    bug_tools_.BugTools()
    var_12 = float
    bug_tools_.BugTools.verify_bug(
        bug=(),
        user={
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.": "US35 - As a project manager, I want to label bugs as private so\n        that sensitive issues aren't visible to everyone.,Priority is not valid,new",
            "comment": True,
        },
        result=var_12,
        notes=var_12,
    )
    var_14 = lambda *args, **kwargs: True
    bug_tools_.BugTools.merge_bugs(
        bugs=None, user=-2234, duplicate_id=var_14, original_id=var_14
    )
