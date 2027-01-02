#  This file was automatically generated using Pynguin.
# US11 to US18, US20 and US36 - BugWorkflow
# White-box technique: Mutation Testing

import pytest
import sys
import source.bug_workflow

bug_workflow_ = sys.modules["source.bug_workflow"]


@pytest.mark.xfail(strict=True)
def test_0():
    bug_workflow_.BugWorkflow.check_attachments(attachments=(14,))


def test_1():
    var_0 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=("\n[f5*U?z'B", -992, 2964), start_id=[], target_id=None
    )
    assert var_0 is False
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


def test_2():
    var_9 = bug_workflow_.BugWorkflow()
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    with pytest.raises(ValueError):
        var_9.run_saved_filter(user=None, name=var_9, saved_filters=var_9, bugs=var_9)


@pytest.mark.xfail(strict=True)
def test_3():
    bug_workflow_.BugWorkflow.resolution_hours(bug=set())


@pytest.mark.xfail(strict=True)
def test_4():
    var_13 = set
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.format_summary_report(report=var_13)


def test_5():
    bug_workflow_.BugWorkflow.newest_first(bugs=())
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


def test_6():
    bug_workflow_.BugWorkflow()
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


def test_7():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.read_date_range(date_from={0}, date_to={})


@pytest.mark.xfail(strict=True)
def test_8():
    var_26 = bug_workflow_.BugWorkflow()
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    var_26.link_bugs(bugs=var_26, user=bytes, bug_id={}, other_id=bool, link_type=None)


@pytest.mark.xfail(strict=True)
def test_9():
    bug_workflow_.BugWorkflow.create_automation_rule(
        user=complex(-892.67486, -1621.76),
        rules=complex(41.833, -1132.2),
        name=[False],
        event="L.\x0b_",
        conditions="yZ1hc",
        actions=(1, "automation"),
    )


def test_10():
    var_6 = bug_workflow_.BugWorkflow.is_blank(
        text=b"\xb2lU\xaf\xcd\xe1/d\xf5\xb6}\x10gj\xfa"
    )
    assert var_6 is False
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


@pytest.mark.xfail(strict=True)
def test_11():
    bug_workflow_.BugWorkflow.get_deadline(bug={False, 3600})


def test_12():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_filters(
            user=1390, filters=complex(-1789.58, 756.7204317)
        )


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = bug_workflow_.BugWorkflow
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.save_search_filter(
        saved_filters=complex(3765.6425, 1229.0),
        user=var_0,
        name=var_0,
        filters=-2285.3,
        overwrite=b"\xa7\xda\xb1\x811\x94\x85\xf7\xd4L\xd6\xe1",
    )


def test_14():
    var_14 = bug_workflow_.BugWorkflow.matches_choices(
        value="dn+P|T\x0bM?", choices="{u9"
    )
    assert var_14 is False
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


@pytest.mark.xfail(strict=True)
def test_15():
    bug_workflow_.BugWorkflow.transition_status(
        bug="add_tag-high-add_comment-add_tag", user=-67.32, new_status=["<[i4a", 90.8]
    )


@pytest.mark.xfail(strict=True)
def test_16():
    bug_workflow_.BugWorkflow.run_saved_filter(
        user=(False, "add_tag:has a new status:add_tag"),
        name=True,
        saved_filters={"new": 1},
        bugs=set(),
    )


@pytest.mark.xfail(strict=True)
def test_17():
    var_12 = bug_workflow_.BugWorkflow.hours_text(hours={})
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.find_candidates(
        users={
            "Only an active admin can create users": -3547.45,
            "groups": -1077.94,
            "Your role cannot link bugs": False,
        },
        component=complex(908.051, -4192.4390486),
        developer_components=var_12,
    )


def test_18():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_deadline_status(
            bug=["cxJ"], now=True, warning_ratio=complex(-3148.0, 1920.29561)
        )


def test_19():
    bug_workflow_.BugWorkflow.hours_text(hours={})
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


def test_20():
    var_7 = bug_workflow_.BugWorkflow.next_bug_id(bugs="Q^y5I;in^4hwwa\t")
    assert var_7 == "BUG-16"
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


def test_21():
    var_13 = bug_workflow_.BugWorkflow()
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    var_13.read_choices(value=var_13, allowed=[var_13], name=var_13)


@pytest.mark.xfail(strict=True)
def test_22():
    bug_workflow_.BugWorkflow.matches_assignee(
        bug=b"^:\xa9=", assignee=complex(1783.8, 1547.19809)
    )


@pytest.mark.xfail(strict=True)
def test_23():
    bug_workflow_.BugWorkflow.read_choices(
        value=[-2015, 3], allowed={}, name=["3pt8DGqmlj(7%", 1452.67, True]
    )


@pytest.mark.xfail(strict=True)
def test_24():
    bug_workflow_.BugWorkflow.rule_notify(
        bug=2910.04,
        target=-181,
        event={
            -2039.15,
            "BUG-4",
            "No vote to withdrawwResolution is requiredwadd_tagwresolution",
        },
        users={2},
    )


def test_25():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.assign_bug(
            bug="}AJO?",
            user=None,
            users=None,
            bugs="Supply content for this replacement",
        )


@pytest.mark.xfail(strict=True)
def test_26():
    bug_workflow_.BugWorkflow.can_be_notified(
        bug=None, user=["J\\BWq@KH\\/jH$e|~k~D"], watcher=871.6
    )


@pytest.mark.xfail(strict=True)
def test_27():
    bug_workflow_.BugWorkflow.assign_bug(
        bug=False,
        user=(False, 207, 518.91),
        users=2745.15,
        bugs=b"\x90\xd3\x7f\xf4\x9c\xeb\x96",
    )


@pytest.mark.xfail(strict=True)
def test_28():
    bug_workflow_.BugWorkflow.set_deadline(
        bug=158.75,
        user=b"O\x926\xb0\xff\xb5\xf4r\xcc\xea,\xa6E \xe8\r\xb1W\x19",
        deadline=("add_tag",),
        reason=[],
    )


@pytest.mark.xfail(strict=True)
def test_29():
    bug_workflow_.BugWorkflow.matches_dates(
        bug=set(), start={"Version renamed": 1164.31}, end=b"\xae\x0e\x90"
    )


@pytest.mark.xfail(strict=True)
def test_30():
    bug_workflow_.BugWorkflow.wants_notification(
        bug=(), event=(3, False, -4672.83), settings=complex(-1510.9, 1445.96064)
    )


@pytest.mark.xfail(strict=True)
def test_31():
    bug_workflow_.BugWorkflow.newest_first(bugs=b"\xc9")


def test_32():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.apply_automation_rules(
            bug=set(), rules=(True, -463.88), event=False, users=0
        )


@pytest.mark.xfail(strict=True)
def test_33():
    bug_workflow_.BugWorkflow.matches_keyword(
        bug={}, keyword=b"%7\xf7\xb4\x9d\x8a>\xd2\x9e!\x9eS\xb7\x1c\xfeI\xc5"
    )


@pytest.mark.xfail(strict=True)
def test_34():
    bug_workflow_.BugWorkflow.manage_notifications(
        bug=True,
        user=3,
        event=-465,
        preferences=None,
        users=complex(-2685.365418, 649.9),
    )


@pytest.mark.xfail(strict=True)
def test_35():
    var_4 = set
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.run_action(
        bug=var_4, action=var_4, event=var_4, users=complex(-1407.6, 2980.1)
    )


@pytest.mark.xfail(strict=True)
def test_36():
    bug_workflow_.BugWorkflow.search_bugs(bugs={True}, user=False)


def test_37():
    var_26 = list
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.rule_assign(
        bug=var_26,
        username=var_26,
        users={
            "Marked as the original of ": -3799.54,
            "Please enter a username and password": 20,
        },
    )


@pytest.mark.xfail(strict=True)
def test_38():
    var_15 = int
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.submit_bug(
        bugs=[],
        user={"BvYU", -2021},
        project=var_15,
        title=(),
        description=[],
        severity=complex(1826.84219, -2644.6),
        priority=var_15,
        reproduction_steps=set(),
    )


@pytest.mark.xfail(strict=True)
def test_39():
    bug_workflow_.BugWorkflow.generate_summary_report(bugs=True, user=-686)


def test_40():
    bug_workflow_.BugWorkflow.find_filter_name(own_filters=[], name=771)
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


def test_41():
    var_14 = bug_workflow_.BugWorkflow.matches_assignee(
        bug=complex(615.7682, 224.9342), assignee=None
    )
    assert var_14 is True
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


def test_42():
    bug_workflow_.BugWorkflow.average_hours(records=())
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


def test_43():
    bug_workflow_.BugWorkflow()
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_deadline_status(
            bug=None, now=(500.02,), warning_ratio=complex(-2373.62, 852.297)
        )


def test_44():
    var_34 = -17
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.find_filter_name(own_filters=[], name=771)
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.set_deadline(
            bug=None, user=var_34, deadline=var_34, reason=945.28
        )


def test_45():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.apply_automation_rules(
            bug=None,
            rules=(1459,),
            event={-1507.03, "k\x0b)Oop2#j\tPs"},
            users=("name:BUG-4:(1907.25-504.3665j) hours:1",),
        )


def test_46():
    var_9 = bug_workflow_.BugWorkflow.find_filter_name(own_filters=[], name=771)
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.find_candidates(
        users={}, component=var_9, developer_components=-394
    )


def test_47():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.transition_status(
            bug=None, user=complex(1655.67, -2058.558031), new_status=-445.9
        )


def test_48():
    var_0 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=("\n[f5*U?z'B", -992, 2964), start_id=[], target_id=None
    )
    assert var_0 is False
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    var_6 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    assert var_6 is True


def test_49():
    var_39 = bug_workflow_.BugWorkflow.conditions_met(bug=True, conditions={})
    assert var_39 is True
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


def test_50():
    bug_workflow_.BugWorkflow.hours_text(hours=None)
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


@pytest.mark.xfail(strict=True)
def test_51():
    bug_workflow_.BugWorkflow.conditions_met(
        bug=(
            3036.42,
            "add_tag-high-add_comment-add_tagNo vote to withdrawFilter name must be BUG-4",
        ),
        conditions="count",
    )


def test_52():
    var_18 = bug_workflow_.BugWorkflow.matches_keyword(bug=-1396, keyword=None)
    assert var_18 is True
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = bug_workflow_.BugWorkflow.read_choices(
        value=None, allowed={}, name="/To^QQh@L>%,6!"
    )
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    var_1 = lambda *args, **kwargs: 2
    bug_workflow_.BugWorkflow.find_candidates(
        users=var_0, component=var_1, developer_components={}
    )


def test_54():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_action(action={"developer": True})


def test_55():
    var_21 = bug_workflow_.BugWorkflow.find_filter_name(own_filters=[], name=771)
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.read_date_range(date_from=var_21, date_to=var_21)


def test_56():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.transition_status(
            bug=True, user=None, new_status=None
        )


def test_57():
    var_9 = bug_workflow_.BugWorkflow.average_hours(records=())
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    var_10 = bug_workflow_.BugWorkflow.can_be_notified(
        bug=var_9, user=complex(2325.7294758, 499.452764), watcher=var_9
    )
    assert var_10 is False


@pytest.mark.xfail(strict=True)
def test_58():
    bug_workflow_.BugWorkflow.average_hours(
        records=b"\x0b\xc1\x99\xa1\x87\x1f\x18\xb0*\x04\\\x82"
    )


def test_59():
    bug_workflow_.BugWorkflow.find_filter_name(
        own_filters={
            "Please enter your current password": False,
            "User is deactivated": -13.51,
        },
        name="{)fxQ",
    )
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


def test_60():
    var_27 = lambda *args, **kwargs: True
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.create_automation_rule(
            user=None,
            rules=(),
            name=False,
            event=var_27,
            conditions=var_27,
            actions=b"]\xf2\xce\xeen\x08\x93O\xbc\x830\x1b",
        )


def test_61():
    bug_workflow_.BugWorkflow()
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    var_18 = list
    var_19 = bug_workflow_.BugWorkflow.rule_assign(
        bug=var_18,
        username=var_18,
        users={
            "Marked as the original of ": -3799.54,
            "Please enter a username and password": 20,
        },
    )
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.save_search_filter(
            saved_filters=1015, user=var_19, name=[], filters=-567.94
        )


def test_62():
    var_8 = float
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    var_9 = bug_workflow_.BugWorkflow.matches_choices(value=var_8, choices=None)
    assert var_9 is True


def test_63():
    var_4 = int
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.link_bugs(
            bugs=[], user=None, bug_id=-1858.45, other_id=None, link_type=var_4
        )


def test_64():
    var_35 = object
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.manage_notifications(
            bug=var_35, user=None, event=var_35, preferences=set(), users=None
        )


def test_65():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.generate_summary_report(
            bugs=complex(3560.6062, 2832.648345),
            user=None,
            group_by={
                "Data file was empty, starting with no data": -1552.24,
                "component": -858,
            },
        )


@pytest.mark.xfail(strict=True)
def test_66():
    var_21 = bug_workflow_.BugWorkflow.find_filter_name(own_filters=[], name=771)
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.matches_dates(
        bug=complex(1370.45133, 1261.1157),
        start=var_21,
        end=b"\xf5\xa7\xed\xf5\xc6F\xa6\xca>\xd7\xc2\xd7",
    )


def test_67():
    var_17 = bug_workflow_.BugWorkflow()
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    with pytest.raises(ValueError):
        var_17.read_date_range(date_from=None, date_to=var_17)


@pytest.mark.xfail(strict=True)
def test_68():
    var_40 = bug_workflow_.BugWorkflow()
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    var_40.check_attachments(attachments=[])
    bug_workflow_.BugWorkflow.average_hours(records=(1, -1030.33))


def test_69():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_deadline_status(
            bug=False, now=None, warning_ratio=-2696.32
        )


def test_70():
    var_15 = bool
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.count_workload(username=True, bug=var_15, bugs={})


def test_71():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_deadline_status(
            bug=False, now=False, warning_ratio=False
        )


def test_72():
    var_26 = bug_workflow_.BugWorkflow()
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    var_27 = lambda *args, **kwargs: 2
    with pytest.raises(ValueError):
        var_26.assign_bug(
            bug=None,
            user=var_27,
            users=b"\x7f\xff\xd4r5\xaa\xab\x88\x10\xb5\xa5}",
            bugs=var_27,
        )


def test_73():
    var_9 = bug_workflow_.BugWorkflow.find_filter_name(own_filters=[], name=771)
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    var_10 = bug_workflow_.BugWorkflow.find_candidates(
        users={}, component=var_9, developer_components=-394
    )
    var_13 = dict
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.manage_notifications(
            bug=var_9,
            user="pL>DT:lx2SJj\rSj\x0bh",
            event=var_10,
            preferences=var_13,
            users=(-1611.27,),
        )


@pytest.mark.xfail(strict=True)
def test_74():
    var_0 = bug_workflow_.BugWorkflow.matches_dates(bug=set(), start=None, end=None)
    assert var_0 is True
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.linked_ids(
        bug=var_0,
        link_type={
            "Version must look like 1.2 or 1.2.3:add_tag-high-add_comment-add_tag:Only an active admin can deactivate users:add_comment",
            606,
        },
    )


def test_75():
    var_21 = bug_workflow_.BugWorkflow.find_filter_name(own_filters=[], name=771)
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    var_39 = tuple
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.search_bugs(
            bugs=var_39, user=var_21, date_from=var_39, keyword=var_39
        )


def test_76():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_condition(
            condition={
                "Operating system required": False,
                "Filters must be a dictionary": False,
                "description": -39.6,
            }
        )


def test_77():
    var_36 = bug_workflow_.BugWorkflow()
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    with pytest.raises(ValueError):
        var_36.check_deadline_status(bug=26, now=var_36, warning_ratio=158)


def test_78():
    bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "project manager": 589.78,
            "Version already exists or is archived": 1901.97,
        },
        username=True,
    )
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }


def test_79():
    var_18 = abs
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.submit_bug(
            bugs=-881,
            user=None,
            project=True,
            title={-1739.55, "-EU)dBA5:5?9E_", -1944.5},
            description=True,
            severity=complex(3534.19, 4454.5),
            priority={},
            reproduction_steps=var_18,
        )


def test_80():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_filters(
            user=complex(671.66747, -945.1),
            filters={
                "Assignee cannot be blank": 691,
                "[0-9]+\\.[0-9]+(\\.[0-9]+)?": 2050,
                "Condition needs a list of values for ": 576.49,
            },
        )


@pytest.mark.xfail(strict=True)
def test_81():
    bug_workflow_.BugWorkflow.check_filters(user=True, filters={})


def test_82():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.set_deadline(
            bug=False, user=None, deadline=b"rd\xa3\xedp\x08\xfdd\xf3o", reason=set()
        )


def test_83():
    var_14 = bug_workflow_.BugWorkflow.matches_assignee(
        bug=complex(615.7682, 224.9342), assignee=None
    )
    assert var_14 is True
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    var_21 = bug_workflow_.BugWorkflow.hours_text(hours=var_14)
    var_23 = list
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.read_date_range(date_from=var_21, date_to=var_23)


@pytest.mark.xfail(strict=True)
def test_84():
    var_18 = bug_workflow_.now_text()
    assert bug_workflow_.SUBMIT_ROLES == [
        "tester",
        "developer",
        "project manager",
        "admin",
    ]
    assert bug_workflow_.MAX_TITLE_LENGTH == 100
    assert bug_workflow_.VERSION_PATTERN == "[0-9]+\\.[0-9]+(\\.[0-9]+)?"
    assert bug_workflow_.ALLOWED_ATTACHMENT_TYPES == [
        ".png",
        ".jpg",
        ".jpeg",
        ".pdf",
        ".txt",
        ".log",
    ]
    assert bug_workflow_.MAX_ATTACHMENT_SIZE == 5242880
    assert bug_workflow_.ALLOWED_TRANSITIONS == {
        "Open": ["In Progress"],
        "In Progress": ["Resolved"],
        "Resolved": ["Closed", "Reopened"],
        "Closed": ["Reopened"],
        "Reopened": ["In Progress"],
    }
    assert bug_workflow_.DEFAULT_PREFERENCES == {
        "mute_all": False,
        "events": [
            "created",
            "status_changed",
            "assigned",
            "comment_added",
            "priority_changed",
            "deadline_overdue",
            "resolved",
        ],
        "min_severity": "low",
        "muted_bugs": [],
    }
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_18, start_id=var_18, target_id=complex(124.5, 2512.4210798)
    )
