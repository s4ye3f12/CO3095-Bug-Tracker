#  This file was automatically generated using Pynguin.
# US11 to US18, US20 and US36 - BugWorkflow
# Black-box technique: Random Testing

import pytest
import sys
import source.bug_workflow

bug_workflow_ = sys.modules["source.bug_workflow"]


def test_0():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_1():
    bug_workflow_.BugWorkflow()


def test_2():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


def test_3():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_4():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_5():
    var_1 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = bug_workflow_.BugWorkflow.next_bug_id(bugs=var_1)
    var_4 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_4, start_id=var_4, target_id=var_4
    )
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs={}, start_id=var_2, target_id=var_4
    )


def test_6():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_3.matches_choices(value=var_4, choices=None)


def test_7():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_8():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_9 = bug_workflow_.BugWorkflow()
    var_10 = lambda *args, **kwargs: -1501
    var_9.matches_choices(value=var_10, choices=None)
    var_9.rule_assign(
        bug=False,
        username=var_0,
        users={
            "Alias renamed": -131.37,
            "Comment does not exist": 1000,
            "operator": 4844.33,
        },
    )


def test_9():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_7 = bug_workflow_.BugWorkflow()
    var_8 = lambda *args, **kwargs: -1501
    var_7.matches_choices(value=var_8, choices=None)
    bug_workflow_.BugWorkflow.hours_text(hours={":", 10, 854.41})


def test_10():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_4.matches_choices(value=var_5, choices=None)


def test_11():
    var_0 = bug_workflow_.BugWorkflow
    bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "New password must be at least 8 characters": 2866,
            "Created date": 1483.35,
            "Marked as the original of ": 2113.94,
        },
        username=var_0,
    )


def test_12():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_3, start_id=var_3, target_id=var_3
    )
    var_8 = bug_workflow_.BugWorkflow()
    var_9 = lambda *args, **kwargs: -1501
    var_8.matches_choices(value=var_9, choices=None)


def test_13():
    var_0 = bug_workflow_.BugWorkflow
    bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "New password must be at least 8 characters": 2866,
            "Created date": 1483.35,
            "Marked as the original of ": 2113.94,
        },
        username=var_0,
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = bug_workflow_.BugWorkflow()
    var_7 = lambda *args, **kwargs: -1501
    var_6.matches_choices(value=var_7, choices=None)
    var_10 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_10, start_id=var_10, target_id=var_10
    )
    bug_workflow_.BugWorkflow.hours_text(hours=-1415.2)


@pytest.mark.xfail(strict=True)
def test_14():
    bug_workflow_.BugWorkflow.create_automation_rule(
        user=2,
        rules=set(),
        name=b"\x89\xce\xd3\x95\xb9&D\x14{]j\xfa\xab)\tb\x05",
        event=set(),
        conditions=b"\xc4\xb2\x08\xf6\xd63\x1c\xa5\x94\x96Y\x11\xb7\xbb\xd8 \xda\x07",
        actions=3116.0,
    )


@pytest.mark.xfail(strict=True)
def test_15():
    bug_workflow_.BugWorkflow.linked_ids(bug={}, link_type=[])


def test_16():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.read_date_range(date_from=[], date_to={})


def test_17():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_18():
    var_0 = lambda *args, **kwargs: False
    bug_workflow_.BugWorkflow.rule_notify(
        bug=None, target=var_0, event=var_0, users=False
    )


def test_19():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_20():
    lambda *args, **kwargs: [-807.94]


@pytest.mark.xfail(strict=True)
def test_21():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.is_blank(text=False)


def test_22():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.transition_status(
            bug=None,
            user="B3s|2^",
            new_status={
                False,
                "Bug unavailable:watchers:has a new comment:Title is required",
            },
        )


@pytest.mark.xfail(strict=True)
def test_23():
    var_0 = bool
    bug_workflow_.BugWorkflow.read_date(text=var_0, name=var_0)


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = bug_workflow_.BugWorkflow()
    var_1 = lambda *args, **kwargs: 2824
    var_0.create_automation_rule(
        user=False, rules=var_1, name=var_0, event=var_1, conditions=(), actions=[]
    )


@pytest.mark.xfail(strict=True)
def test_25():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow()
    bug_workflow_.BugWorkflow.create_automation_rule(
        user=set(),
        rules=-3488,
        name="watchers",
        event=var_1,
        conditions=var_0,
        actions=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_26():
    bug_workflow_.BugWorkflow.format_summary_report(report=-725.38)


def test_27():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_28():
    var_0 = bug_workflow_.BugWorkflow()
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_0.run_saved_filter(
        user=var_0, name=b"\xb2\xd0\xc2\xee&", saved_filters=var_0, bugs=var_0
    )


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.search_bugs(
        bugs=1465.2, user=False, status=set(), severity=var_0
    )


def test_30():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.read_date_range(
            date_from=[], date_to=complex(-2821.7924, 1038.312)
        )


@pytest.mark.xfail(strict=True)
def test_31():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    bug_workflow_.BugWorkflow.manage_notifications(
        bug="=|V}:.n>\x0c,", user=var_0, event=var_1, preferences=var_3, users=True
    )


def test_32():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


def test_33():
    var_0 = object
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_deadline_status(
            bug=var_0, now=None, warning_ratio=0
        )


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = bug_workflow_.BugWorkflow()
    var_1 = hash
    var_0.assign_bug(
        bug=var_1, user=var_1, users=var_1, bugs=var_1, developer_components=var_1
    )


def test_35():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_36():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_37():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.is_blank(text=[])


@pytest.mark.xfail(strict=True)
def test_39():
    bug_workflow_.BugWorkflow.find_filter_name(
        own_filters=b'\xf1\xc7\xee3\x93E.o\xf9\x88\x0f"\xda2\x16\xaa\xec\x12\xa5',
        name=1523.37,
    )


def test_40():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_41():
    var_0 = bug_workflow_.BugWorkflow()
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_0.matches_dates(bug=(-3879.22,), start=-239.67, end={-311.04, -3956.65})


@pytest.mark.xfail(strict=True)
def test_42():
    var_0 = bug_workflow_.BugWorkflow()
    var_1 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )
    bug_workflow_.BugWorkflow.search_bugs(
        bugs=var_0, user=var_1, assignee=var_2, keyword=var_0
    )


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.assign_bug(
        bug=var_0,
        user=var_1,
        users=b"\x97\xc3'v\xff\xfd\\\x94nU\x1e\x17o\xe4\xfe\xe8",
        bugs="a=o<fOIOiH",
    )


def test_44():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


@pytest.mark.xfail(strict=True)
def test_45():
    bug_workflow_.BugWorkflow.is_blank(text={})


def test_46():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


def test_47():
    bug_workflow_.BugWorkflow()


def test_48():
    var_0 = lambda *args, **kwargs: "Open\nwatchers\nwatchers\nwatchers"
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.read_date_range(
            date_from={
                "From date cannot be after the to date": 2914.17,
                "Enabled events are not valid for ": "d\n5D\tU",
            },
            date_to=var_0,
        )


@pytest.mark.xfail(strict=True)
def test_49():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow()
    var_1.newest_first(bugs=var_1)


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = lambda *args, **kwargs: "NK>OH=S=5!"
    bug_workflow_.BugWorkflow.submit_bug(
        bugs=var_0,
        user=var_0,
        project=[],
        title=None,
        description=var_0,
        severity=[True],
        priority=var_0,
        reproduction_steps=True,
    )


@pytest.mark.xfail(strict=True)
def test_51():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = repr
    bug_workflow_.BugWorkflow.create_automation_rule(
        user=var_0,
        rules=var_0,
        name="P4@%-eM\x0btkS\\7w+e*g",
        event=complex(1821.727, -1450.0),
        conditions=var_0,
        actions=var_1,
    )


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = bug_workflow_.BugWorkflow()
    var_1 = tuple
    var_0.read_choices(value={True, 1420, "(T/}E)l~tPwksv"}, allowed=var_1, name=())


@pytest.mark.xfail(strict=True)
def test_53():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = lambda *args, **kwargs: 584
    bug_workflow_.BugWorkflow.transition_status(
        bug=b"\xb07\x06\xf2\x07\xb6{\x14gcZ",
        user=var_4,
        new_status=var_4,
        resolution="watchers@watchers@Missing or ambiguous attachment",
    )


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.assign_bug(
        bug={True}, user=var_0, users=var_0, bugs="Bug IDs are reserved,watchers"
    )


@pytest.mark.xfail(strict=True)
def test_55():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    var_3 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.transition_status(bug=var_3, user=var_3, new_status=var_1)


def test_56():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_57():
    var_0 = tuple
    var_1 = hash
    bug_workflow_.BugWorkflow.save_search_filter(
        saved_filters=var_0, user=var_0, name=var_0, filters=var_1
    )


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = bug_workflow_.BugWorkflow()
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )
    var_0.is_blank(text=var_0)


@pytest.mark.xfail(strict=True)
def test_59():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.newest_first(bugs=var_1)


@pytest.mark.xfail(strict=True)
def test_60():
    var_0 = bug_workflow_.BugWorkflow()
    var_0.read_date(text=var_0, name={True, 121, True})


@pytest.mark.xfail(strict=True)
def test_61():
    var_0 = bug_workflow_.BugWorkflow()
    bug_workflow_.BugWorkflow.rule_notify(
        bug=var_0,
        target={"WBX_0aFu`+AAw2kOEJm"},
        event=complex(-1262.8166022, 1173.27056),
        users=var_0,
    )


def test_62():
    bug_workflow_.BugWorkflow.check_attachments(attachments=())


@pytest.mark.xfail(strict=True)
def test_63():
    var_0 = bool
    bug_workflow_.BugWorkflow.assign_bug(
        bug={}, user=var_0, users=var_0, bugs=var_0, developer_components=var_0
    )


@pytest.mark.xfail(strict=True)
def test_64():
    bug_workflow_.BugWorkflow.submit_bug(
        bugs=complex(36.749595, 36.53),
        user=complex(-2127.5208089, 296.3242),
        project=[False, -1758, 583],
        title=False,
        description=-3131,
        severity=1834.15,
        priority=3551.89,
        reproduction_steps=")D ",
        attachments=[-2147, "Bug IDs are reserved", -1018],
    )


@pytest.mark.xfail(strict=True)
def test_65():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = lambda *args, **kwargs: 'm(/f9]i"*x+,L'
    bug_workflow_.BugWorkflow.matches_keyword(bug=var_1, keyword=1155.09)


def test_66():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.read_date_range(
            date_from=complex(1273.2008323, -1591.633507), date_to={}
        )


@pytest.mark.xfail(strict=True)
def test_67():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.is_blank(text=var_1)


@pytest.mark.xfail(strict=True)
def test_68():
    var_0 = bug_workflow_.BugWorkflow()
    var_1 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.search_bugs(bugs=var_0, user=var_0, date_from=var_1)


def test_69():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


@pytest.mark.xfail(strict=True)
def test_70():
    var_0 = repr
    bug_workflow_.BugWorkflow.can_be_notified(bug=2, user=None, watcher=var_0)


@pytest.mark.xfail(strict=True)
def test_71():
    bug_workflow_.BugWorkflow.matches_assignee(
        bug={"y&v\x0c4]u.O"}, assignee=["watchers\nwatchers\nwatchers"]
    )


def test_72():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_73():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_74():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = tuple
    var_2 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    var_3 = bug_workflow_.BugWorkflow()
    var_3.manage_notifications(
        bug=var_2, user=var_0, event=set(), preferences=var_1, users=True
    )


def test_75():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


@pytest.mark.xfail(strict=True)
def test_76():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.matches_assignee(bug=-128, assignee=var_0)


def test_77():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_78():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )


@pytest.mark.xfail(strict=True)
def test_79():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.submit_bug(
        bugs="watcherswwatcherswwatchers",
        user=var_0,
        project=complex(231.4623391, 2168.9),
        title=var_0,
        description=-2698.08,
        severity=var_0,
        priority=var_1,
        reproduction_steps=set(),
        component=[],
        attachments=False,
    )


def test_80():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_81():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_82():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_4, start_id=var_4, target_id=var_4
    )
    var_7 = complex
    bug_workflow_.BugWorkflow.get_deadline(bug=var_7)


def test_83():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )


def test_84():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


def test_85():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow()
    with pytest.raises(ValueError):
        var_1.check_filters(user=(), filters=False)


def test_86():
    hash


@pytest.mark.xfail(strict=True)
def test_87():
    bug_workflow_.BugWorkflow.search_bugs(bugs=None, user=1, date_from=3083.39)


def test_88():
    lambda *args, **kwargs: False


def test_89():
    bug_workflow_.BugWorkflow()


@pytest.mark.xfail(strict=True)
def test_90():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow()
    var_4.transition_status(bug=2070.98, user=var_0, new_status={})


def test_91():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


@pytest.mark.xfail(strict=True)
def test_92():
    bug_workflow_.BugWorkflow.can_see_bug(bug={}, user=None)


def test_93():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_94():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0,
        start_id={"Choose cast or withdraw": "m+)+\x0bCL:/-`2+9\\+\r"},
        target_id=var_0,
    )


def test_95():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow()
    var_5 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_5, start_id=var_5, target_id=var_5
    )
    with pytest.raises(ValueError):
        var_1.apply_automation_rules(
            bug=b"\xa2b\xa5f(LS\x07\xc0\xf3\xb7\xd2\x82\xcd\xaa\xc1\xabSx",
            rules=var_5,
            event={-3608.98, 2067.41},
            users=b"B\xdf%\xd4n\xeeg\xca\x0e\x7ft\xc0\xb8\xbe8c",
        )


@pytest.mark.xfail(strict=True)
def test_96():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_4, start_id=var_4, target_id=var_4
    )
    bug_workflow_.BugWorkflow.read_date(text=[], name=set())


def test_97():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow()
    with pytest.raises(ValueError):
        var_1.apply_automation_rules(
            bug=set(),
            rules=b"\x80\xa2\xcc\xbbP\x82\x05\xb3\xe6\x9d\x95",
            event=var_0,
            users=var_0,
        )


def test_98():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_99():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_100():
    bug_workflow_.BugWorkflow.run_saved_filter(
        user=complex(690.249, 2626.1),
        name=None,
        saved_filters=complex(-4032.54011, -1261.35),
        bugs=None,
    )


def test_101():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_102():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow()
    var_1.newest_first(bugs=var_1)


@pytest.mark.xfail(strict=True)
def test_103():
    var_0 = lambda *args, **kwargs: []
    bug_workflow_.BugWorkflow.wants_notification(
        bug=complex(482.442043, -904.5356234), event=[], settings=var_0
    )


@pytest.mark.xfail(strict=True)
def test_104():
    var_0 = dict
    bug_workflow_.BugWorkflow.run_saved_filter(
        user=complex(2426.2, 2317.2371),
        name=var_0,
        saved_filters=complex(3230.6, -4149.274),
        bugs=("@b'E$\\o2",),
    )


def test_105():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_5 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_5, start_id=var_5, target_id=var_5
    )


def test_106():
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_deadline_status(
            bug=None, now=[], warning_ratio="L_.Fk!"
        )


def test_107():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow()
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )
    with pytest.raises(ValueError):
        var_1.check_filters(user=659.77, filters=var_2)


@pytest.mark.xfail(strict=True)
def test_108():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.search_bugs(
        bugs=(1560.26, -346.42, 1796), user=var_0, assignee=var_0
    )


def test_109():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_110():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )
    bug_workflow_.BugWorkflow.read_choices(value=None, allowed=None, name=2133.99)


@pytest.mark.xfail(strict=True)
def test_111():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )
    bug_workflow_.BugWorkflow.resolution_hours(bug=None)


def test_112():
    abs


def test_113():
    bug_workflow_.BugWorkflow.next_bug_id(bugs="1cHe}]")


def test_114():
    var_4 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_4, start_id=var_4, target_id=var_4
    )
    var_6 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.find_filter_name(own_filters="", name=var_6)


@pytest.mark.xfail(strict=True)
def test_115():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_6 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_6, start_id=var_6, target_id=var_6
    )
    var_3.newest_first(bugs={0, 10})


def test_116():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_117():
    var_3 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_3, start_id=var_3, target_id=var_3
    )
    var_8 = bug_workflow_.BugWorkflow.next_bug_id(bugs="%1R*~YA@?|oC")
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.apply_automation_rules(
            bug=complex(-1477.6929, 2004.0920097), rules=-1258.99, event=var_8, users=()
        )


@pytest.mark.xfail(strict=True)
def test_118():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    var_2 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = bug_workflow_.BugWorkflow.next_bug_id(bugs="%1R*~YA@?|oC")
    var_3.can_be_notified(
        bug=var_2,
        user=var_4,
        watcher={
            "Enter an alias": "BUG-6@watchers",
            "both": "/gmMEoch;L",
            "Unsupported field": 'O"WqlQZaq7D',
        },
    )


@pytest.mark.xfail(strict=True)
def test_119():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = bug_workflow_.BugWorkflow()
    var_3 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.transition_status(
        bug=var_3, user=[3, ""], new_status=var_0, resolution=var_2
    )


@pytest.mark.xfail(strict=True)
def test_120():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow()
    var_3 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_3, start_id=var_3, target_id=var_3
    )
    var_1.read_date(text=var_3, name=var_3)


@pytest.mark.xfail(strict=True)
def test_121():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.matches_choices(
        value={},
        choices={"Reason is required to change the default deadline": "watchers"},
    )


@pytest.mark.xfail(strict=True)
def test_122():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.resolution_hours(bug=4424.49)


def test_123():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_124():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


def test_125():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_126():
    bug_workflow_.BugWorkflow.read_date(
        text=complex(-7689.0, 1948.0), name=b"\xf6\x97\xd8\x85\x97/\x9e\x9e\xc2u\x1b"
    )


@pytest.mark.xfail(strict=True)
def test_127():
    var_0 = repr
    bug_workflow_.BugWorkflow.save_search_filter(
        saved_filters=6675.18,
        user=3452,
        name="v[OgKqzP{XYav7",
        filters=var_0,
        overwrite=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_128():
    var_0 = abs
    bug_workflow_.BugWorkflow.search_bugs(
        bugs=b"B\xe09\xe1\x8e\x17Z\x0e\xa6\xfd\xcc\xbbJx \x046\xcd\x84",
        user=var_0,
        status=None,
    )


def test_129():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_7 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_7, start_id=var_7, target_id=var_7
    )


@pytest.mark.xfail(strict=True)
def test_130():
    var_3 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_6, start_id=var_6, target_id=var_6
    )
    bug_workflow_.BugWorkflow.find_filter_name(own_filters=var_3, name=var_6)


def test_131():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_132():
    var_1 = bool
    bug_workflow_.BugWorkflow.transition_status(
        bug=var_1, user=var_1, new_status=(True,)
    )


@pytest.mark.xfail(strict=True)
def test_133():
    var_2 = bug_workflow_.BugWorkflow()
    var_3 = bug_workflow_.BugWorkflow.next_bug_id(bugs="%1R*~YA@?|oC")
    var_2.find_filter_name(own_filters=var_3, name=var_2)


def test_134():
    var_0 = bug_workflow_.BugWorkflow()
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = tuple
    var_5 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_4, start_id=var_4, target_id=var_4
    )
    var_7 = bug_workflow_.BugWorkflow()
    with pytest.raises(ValueError):
        var_7.apply_automation_rules(bug=var_5, rules=set(), event=var_0, users=var_5)


@pytest.mark.xfail(strict=True)
def test_135():
    bug_workflow_.BugWorkflow.get_deadline(bug=complex(-4219.94, -2365.234))


@pytest.mark.xfail(strict=True)
def test_136():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    var_3 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.assign_bug(bug=var_1, user=True, users=var_3, bugs=-1052)


@pytest.mark.xfail(strict=True)
def test_137():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = tuple
    var_2 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    var_4 = bug_workflow_.BugWorkflow()
    var_4.can_be_notified(bug=var_1, user=var_1, watcher=var_2)


def test_138():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_139():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


@pytest.mark.xfail(strict=True)
def test_140():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow.next_bug_id(bugs=var_0)
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )
    var_6 = bug_workflow_.BugWorkflow()
    var_6.generate_summary_report(
        bugs=var_1, user={"blocks": 302.7, ".pdf": 491.5}, date_to=False, group_by=var_2
    )


@pytest.mark.xfail(strict=True)
def test_141():
    bug_workflow_.BugWorkflow.get_deadline(bug=())


@pytest.mark.xfail(strict=True)
def test_142():
    var_4 = bug_workflow_.BugWorkflow.next_bug_id(bugs="%1R*~YA@?|oC")
    var_6 = bug_workflow_.BugWorkflow()
    var_7 = tuple
    var_8 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_7, start_id=var_7, target_id=var_7
    )
    var_6.blocks_chain_reaches(bugs=var_8, start_id=1, target_id=var_4)


def test_143():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_144():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


def test_145():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_146():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.create_automation_rule(
        user=(),
        rules=var_0,
        name=complex(-2517.0, -3481.4),
        event=complex(359.596, -1119.8803),
        conditions={},
        actions=[],
    )


@pytest.mark.xfail(strict=True)
def test_147():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_4, start_id=var_4, target_id=var_4
    )
    bug_workflow_.BugWorkflow.read_date(text=var_4, name=var_3)


@pytest.mark.xfail(strict=True)
def test_148():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = bug_workflow_.BugWorkflow()
    var_6.rule_notify(bug=-329.76, target=[], event=-978.07, users="watchers")


@pytest.mark.xfail(strict=True)
def test_149():
    var_2 = bug_workflow_.BugWorkflow.next_bug_id(bugs="%1R*~YA@?|oC")
    var_3 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_5 = bug_workflow_.BugWorkflow()
    var_6 = object
    var_5.submit_bug(
        bugs=var_6,
        user={-4954.33, True},
        project=var_6,
        title=None,
        description=(1529,),
        severity=var_2,
        priority=var_3,
        reproduction_steps=set(),
    )


@pytest.mark.xfail(strict=True)
def test_150():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    var_4 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_5 = bug_workflow_.BugWorkflow.next_bug_id(bugs=var_4)
    bug_workflow_.BugWorkflow.rule_notify(
        bug="US19 - As a scrum master, I want to add bugs to a sprint only if\n        there is enough capacity so that a sprint is not overloaded.",
        target=var_0,
        event=var_5,
        users=var_0,
    )


def test_151():
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = bug_workflow_.BugWorkflow.next_bug_id(bugs="%1R*~YA@?|oC")
    with pytest.raises(ValueError):
        var_4.check_filters(user="&juT", filters=var_5)


@pytest.mark.xfail(strict=True)
def test_152():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow()
    var_8 = set
    var_4.run_saved_filter(
        user=var_1, name=2, saved_filters=var_8, bugs="+tn.#p=zk\x0c_PLv$8G"
    )


def test_153():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )


@pytest.mark.xfail(strict=True)
def test_154():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_6, start_id=var_6, target_id=var_6
    )
    bug_workflow_.BugWorkflow.newest_first(bugs=var_0)


def test_155():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.hours_text(hours=var_1)


def test_156():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    var_2 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.save_search_filter(
            saved_filters=var_1, user=None, name=var_0, filters=var_2
        )


@pytest.mark.xfail(strict=True)
def test_157():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.manage_notifications(
        bug=('E1tY"pdQD:vOE\x0c',),
        user=var_0,
        event=var_0,
        preferences=var_0,
        users=var_1,
    )


def test_158():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    var_3 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow.next_bug_id(bugs=var_3)
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.read_date_range(date_from=True, date_to=var_4)


def test_159():
    int


def test_160():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_161():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


def test_162():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


@pytest.mark.xfail(strict=True)
def test_163():
    var_1 = bug_workflow_.BugWorkflow()
    var_2 = bug_workflow_.BugWorkflow.next_bug_id(bugs="%1R*~YA@?|oC")
    var_3 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_3, start_id=var_3, target_id=var_3
    )
    var_1.assign_bug(bug=var_2, user=var_1, users=10, bugs=var_2)


def test_164():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    var_6 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_7 = bug_workflow_.BugWorkflow.next_bug_id(bugs=var_6)
    var_8 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_filters(user=var_7, filters=var_8)


@pytest.mark.xfail(strict=True)
def test_165():
    var_3 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_3, start_id=var_3, target_id=var_3
    )
    var_7 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.average_hours(records=var_7)


@pytest.mark.xfail(strict=True)
def test_166():
    bug_workflow_.BugWorkflow.rule_tag(bug=-550, tag=complex(-78.24901, 4117.17))


@pytest.mark.xfail(strict=True)
def test_167():
    var_1 = lambda *args, **kwargs: [2, True]
    bug_workflow_.BugWorkflow.manage_notifications(
        bug=-1054.15, user=var_1, event=var_1, preferences=var_1, users=var_1
    )


@pytest.mark.xfail(strict=True)
def test_168():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = lambda *args, **kwargs: [True, True]
    bug_workflow_.BugWorkflow.read_date(text=var_6, name=var_0)


@pytest.mark.xfail(strict=True)
def test_169():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.run_saved_filter(
        user=var_0, name=var_0, saved_filters=[3, True, '*2[N"\n+wfC-7'], bugs=var_0
    )


def test_170():
    bug_workflow_.BugWorkflow()


def test_171():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_172():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow.next_bug_id(bugs=var_0)
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )
    var_4 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_9 = bug_workflow_.BugWorkflow()
    var_10 = lambda *args, **kwargs: -1501
    var_9.matches_choices(value=var_10, choices=None)
    var_9.search_bugs(
        bugs=var_9, user=var_1, status=var_2, date_from=var_4, keyword=var_6
    )


@pytest.mark.xfail(strict=True)
def test_173():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.resolution_hours(bug=var_1)


@pytest.mark.xfail(strict=True)
def test_174():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_8 = bug_workflow_.BugWorkflow()
    var_9 = lambda *args, **kwargs: -1501
    var_8.matches_choices(value=var_9, choices=None)
    bug_workflow_.BugWorkflow.check_attachments(
        attachments={"Use 3 to 30 characters": "5#$8EBs", "Closed": False}
    )


@pytest.mark.xfail(strict=True)
def test_175():
    var_3 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow.next_bug_id(bugs=var_3)
    var_5 = bug_workflow_.BugWorkflow()
    var_6 = lambda *args, **kwargs: -1501
    var_5.matches_choices(value=var_6, choices=None)
    var_5.generate_summary_report(
        bugs=complex(-734.84, 3588.6), user=var_4, date_from=None, group_by=var_3
    )


def test_176():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow()
    with pytest.raises(ValueError):
        var_1.check_filters(user="6-oasvxB:d!", filters=True)


@pytest.mark.xfail(strict=True)
def test_177():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_3.matches_choices(value=var_4, choices=None)
    var_7 = bug_workflow_.BugWorkflow()
    var_9 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_9, start_id=var_9, target_id=var_9
    )
    bug_workflow_.BugWorkflow.save_search_filter(
        saved_filters=8, user=b"\xb70\x179\xa1o", name=var_7, filters={}
    )


@pytest.mark.xfail(strict=True)
def test_178():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow.next_bug_id(bugs=var_0)
    bug_workflow_.BugWorkflow.can_be_notified(bug=var_1, user=var_1, watcher=var_0)


@pytest.mark.xfail(strict=True)
def test_179():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_7 = bug_workflow_.BugWorkflow()
    var_8 = lambda *args, **kwargs: -1501
    var_7.matches_choices(value=var_8, choices=None)
    bug_workflow_.BugWorkflow.rule_notify(
        bug=var_0, target=var_8, event="watchers", users=set()
    )


def test_180():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_3.matches_choices(value=var_4, choices=None)


@pytest.mark.xfail(strict=True)
def test_181():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.resolution_hours(bug=-1492)


def test_182():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_7 = bug_workflow_.BugWorkflow()
    var_8 = lambda *args, **kwargs: -1501
    var_7.matches_choices(value=var_8, choices=None)


def test_183():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_11 = bug_workflow_.BugWorkflow()
    var_12 = lambda *args, **kwargs: -1501
    var_11.matches_choices(value=var_12, choices=None)


@pytest.mark.xfail(strict=True)
def test_184():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_8 = bug_workflow_.BugWorkflow()
    var_9 = lambda *args, **kwargs: -1501
    var_8.matches_choices(value=var_9, choices=None)
    var_14 = bug_workflow_.BugWorkflow()
    bug_workflow_.BugWorkflow.wants_notification(
        bug=var_9, event=var_9, settings=var_14
    )


@pytest.mark.xfail(strict=True)
def test_185():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    var_2 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.transition_status(
        bug=var_2,
        user=var_1,
        new_status={"U0Dk\x0bnkMm?0IW", 929.15, "}V5j}ojk\\BTPn!<"},
    )


@pytest.mark.xfail(strict=True)
def test_186():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_6 = var_4.matches_choices(value=var_5, choices=None)
    var_7 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_7, start_id=var_7, target_id=var_7
    )
    bug_workflow_.BugWorkflow.wants_notification(
        bug={-2214.6, 2, False}, event=True, settings=var_6
    )


def test_187():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_188():
    var_2 = bug_workflow_.BugWorkflow.next_bug_id(bugs="%1R*~YA@?|oC")
    var_3 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_3, start_id=var_3, target_id=var_3
    )
    bug_workflow_.BugWorkflow.get_deadline(bug=var_2)


@pytest.mark.xfail(strict=True)
def test_189():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_3.matches_choices(value=var_4, choices=None)
    var_7 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_7, start_id=var_7, target_id=var_7
    )
    bug_workflow_.BugWorkflow.newest_first(bugs=complex(223.9392985, -1231.3))


def test_190():
    lambda *args, **kwargs: True


@pytest.mark.xfail(strict=True)
def test_191():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_9 = bug_workflow_.BugWorkflow()
    var_10 = lambda *args, **kwargs: -1501
    var_9.matches_choices(value=var_10, choices=None)
    bug_workflow_.BugWorkflow.is_blank(text=55.33)


@pytest.mark.xfail(strict=True)
def test_192():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow()
    var_3 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_3, start_id=var_3, target_id=var_3
    )
    var_1.newest_first(bugs={True})


@pytest.mark.xfail(strict=True)
def test_193():
    var_2 = tuple
    var_3 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )
    var_7 = bug_workflow_.BugWorkflow()
    var_8 = lambda *args, **kwargs: -1501
    var_7.matches_choices(value=var_8, choices=None)
    var_12 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_7.link_bugs(
        bugs=[], user=var_2, bug_id=var_3, other_id=var_12, link_type=var_12
    )


def test_194():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_4, start_id=var_4, target_id=var_4
    )
    var_11 = bug_workflow_.BugWorkflow()
    var_12 = lambda *args, **kwargs: -1501
    var_11.matches_choices(value=var_12, choices=None)


@pytest.mark.xfail(strict=True)
def test_195():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    var_5 = bug_workflow_.BugWorkflow()
    var_6 = lambda *args, **kwargs: -1501
    var_5.matches_choices(value=var_6, choices=None)
    var_11 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.set_deadline(
        bug=True, user=var_0, deadline=[-1296, ";2"], reason=var_11
    )


@pytest.mark.xfail(strict=True)
def test_196():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_4.matches_choices(value=var_5, choices=None)
    var_7 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_7, start_id=var_7, target_id=var_7
    )
    var_12 = bug_workflow_.BugWorkflow()
    var_12.matches_choices(value=var_12, choices=var_12)


def test_197():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.save_search_filter(
            saved_filters={-2335.44}, user=None, name=b"fF\xd9\x00", filters=False
        )


@pytest.mark.xfail(strict=True)
def test_198():
    var_0 = lambda *args, **kwargs: [979, False]
    bug_workflow_.BugWorkflow.generate_summary_report(
        bugs=(-587.65,), user=var_0, group_by=var_0
    )


@pytest.mark.xfail(strict=True)
def test_199():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.resolution_hours(bug=var_0)


def test_200():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_15 = bug_workflow_.BugWorkflow()
    var_16 = lambda *args, **kwargs: -1501
    var_15.matches_choices(value=var_16, choices=None)


def test_201():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    var_8 = bug_workflow_.BugWorkflow()
    var_10 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    with pytest.raises(ValueError):
        var_8.read_date(text=var_1, name=var_10)


def test_202():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_203():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    var_6 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_8 = bug_workflow_.BugWorkflow()
    var_9 = lambda *args, **kwargs: -1501
    var_8.matches_choices(value=var_9, choices=None)
    var_8.conditions_met(bug=complex(5383.5508, -620.0), conditions=var_6)


def test_204():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_205():
    lambda *args, **kwargs: False


@pytest.mark.xfail(strict=True)
def test_206():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )
    var_5 = bug_workflow_.BugWorkflow()
    var_10 = bug_workflow_.BugWorkflow()
    var_11 = lambda *args, **kwargs: -1501
    var_10.matches_choices(value=var_11, choices=None)
    var_13 = bug_workflow_.BugWorkflow
    bug_workflow_.BugWorkflow.read_date(text=var_13, name=var_5)


def test_207():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


def test_208():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_3.matches_choices(value=var_4, choices=None)


def test_209():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_11 = bug_workflow_.BugWorkflow()
    var_12 = lambda *args, **kwargs: -1501
    var_11.matches_choices(value=var_12, choices=None)


@pytest.mark.xfail(strict=True)
def test_210():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_3.matches_choices(value=var_4, choices=None)
    var_6 = bug_workflow_.BugWorkflow()
    var_7 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_7, start_id=var_7, target_id=var_7
    )
    var_6.submit_bug(
        bugs=complex(855.13, 944.96072),
        user=var_0,
        project=[-2752.58, True, -541.94],
        title=var_4,
        description=var_3,
        severity=var_0,
        priority=var_4,
        reproduction_steps=-3565.54,
        component={"0ve+-Y?{o", 1},
        attachments=var_3,
    )


def test_211():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_5 = bug_workflow_.BugWorkflow()
    var_6 = lambda *args, **kwargs: -1501
    var_5.matches_choices(value=var_6, choices=None)
    var_8 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_8, start_id=var_8, target_id=var_8
    )
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.read_date_range(date_from=False, date_to=None)


@pytest.mark.xfail(strict=True)
def test_212():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_5 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_5, start_id=var_5, target_id=var_5
    )
    var_8 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_10 = bug_workflow_.BugWorkflow()
    var_11 = lambda *args, **kwargs: -1501
    var_10.matches_choices(value=var_11, choices=None)
    bug_workflow_.BugWorkflow.submit_bug(
        bugs=var_0,
        user=var_5,
        project={0, 3},
        title=var_8,
        description=var_8,
        severity=var_5,
        priority=var_0,
        reproduction_steps=var_11,
        component=b"\x13L\xea=0\x10",
    )


@pytest.mark.xfail(strict=True)
def test_213():
    var_0 = lambda *args, **kwargs: "x=R\\3u}\r"
    bug_workflow_.BugWorkflow.set_deadline(
        bug=var_0, user=var_0, deadline=True, reason="Due soon.BUG-6"
    )


@pytest.mark.xfail(strict=True)
def test_214():
    var_1 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = bug_workflow_.BugWorkflow()
    var_3 = bug_workflow_.BugWorkflow.next_bug_id(bugs="%1R*~YA@?|oC")
    var_4 = list
    var_2.create_automation_rule(
        user=var_4,
        rules=var_4,
        name=var_1,
        event=("`oY\nSaN Bo%t\x0cvw",),
        conditions=var_3,
        actions=("6$q,Vw@\tHdkLQ[", 1601, -2395.82),
    )


def test_215():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )


def test_216():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_10 = bug_workflow_.BugWorkflow()
    var_11 = lambda *args, **kwargs: -1501
    var_10.matches_choices(value=var_11, choices=None)
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_deadline_status(
            bug=var_10, now=b"\x98y\n\x15x\xa9ob", warning_ratio=var_0
        )


@pytest.mark.xfail(strict=True)
def test_217():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.get_deadline(bug=var_1)


@pytest.mark.xfail(strict=True)
def test_218():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_5 = var_3.matches_choices(value=var_4, choices=None)
    var_8 = int
    var_3.set_deadline(bug=var_5, user=var_3, deadline=var_4, reason=var_8)


@pytest.mark.xfail(strict=True)
def test_219():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_5 = bug_workflow_.BugWorkflow()
    var_6 = lambda *args, **kwargs: -1501
    var_7 = var_5.matches_choices(value=var_6, choices=None)
    var_8 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_8, start_id=var_8, target_id=var_8
    )
    var_16 = bug_workflow_.BugWorkflow()
    var_16.blocks_chain_reaches(bugs=var_16, start_id=var_8, target_id=var_7)


@pytest.mark.xfail(strict=True)
def test_220():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_5 = bug_workflow_.BugWorkflow()
    var_12 = bug_workflow_.BugWorkflow()
    var_13 = lambda *args, **kwargs: -1501
    var_12.matches_choices(value=var_13, choices=None)
    var_12.save_search_filter(saved_filters=0, user=var_5, name=True, filters=var_1)


@pytest.mark.xfail(strict=True)
def test_221():
    var_2 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_6 = var_4.matches_choices(value=var_5, choices=None)
    bug_workflow_.BugWorkflow.manage_notifications(
        bug=var_6,
        user=var_5,
        event=[
            "BUG-13:watchers:A project with this name already exists",
            "watchers",
            True,
        ],
        preferences=var_2,
        users=-197,
    )


@pytest.mark.xfail(strict=True)
def test_222():
    bug_workflow_.BugWorkflow.linked_ids(bug=(), link_type=-2295)


@pytest.mark.xfail(strict=True)
def test_223():
    var_1 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.rule_notify(
        bug=("yLr", False), target=var_1, event="watchers", users=var_1
    )


@pytest.mark.xfail(strict=True)
def test_224():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.resolution_hours(bug=543.14)


def test_225():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_5 = bug_workflow_.BugWorkflow()
    var_6 = lambda *args, **kwargs: -1501
    var_5.matches_choices(value=var_6, choices=None)


@pytest.mark.xfail(strict=True)
def test_226():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_3.matches_choices(value=var_4, choices=None)
    var_7 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_7, start_id=var_7, target_id=var_7
    )
    var_3.can_be_notified(bug=3, user=complex(-572.5, 4053.78), watcher=var_3)


def test_227():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_7 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_7, start_id=var_7, target_id=var_7
    )


def test_228():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = abs
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.transition_status(
            bug=var_3, user=None, new_status=var_4
        )


@pytest.mark.xfail(strict=True)
def test_229():
    var_0 = bool
    bug_workflow_.BugWorkflow.save_search_filter(
        saved_filters="V\t]VbE=[DWB",
        user=var_0,
        name=[True, -1279.7, False],
        filters={
            "Too many failed attempts, account locked": False,
            "Affected users and age cannot be negative": True,
            "The data file must be a .json file": -989.75,
        },
    )


@pytest.mark.xfail(strict=True)
def test_230():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_10 = bug_workflow_.BugWorkflow()
    var_11 = lambda *args, **kwargs: -1501
    var_10.matches_choices(value=var_11, choices=None)
    bug_workflow_.BugWorkflow.get_deadline(bug=var_0)


@pytest.mark.xfail(strict=True)
def test_231():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.submit_bug(
        bugs=var_0,
        user={False, False},
        project=var_0,
        title={"Warning ratio must be a number from 0 to 1": 474},
        description=var_1,
        severity=2026.76,
        priority=var_0,
        reproduction_steps=var_1,
        component=var_0,
    )


def test_232():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_3.matches_choices(value=var_4, choices=None)


@pytest.mark.xfail(strict=True)
def test_233():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_8 = bug_workflow_.BugWorkflow()
    var_9 = lambda *args, **kwargs: -1501
    var_8.matches_choices(value=var_9, choices=None)
    var_13 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_13, start_id=var_13, target_id=var_13
    )
    var_15 = tuple
    var_19 = repr
    var_8.set_deadline(
        bug=var_15,
        user=var_13,
        deadline=b"\x85\xd9\r\x1e\xce\xa7\xa7}U\x84?+\x98",
        reason=var_19,
    )


def test_234():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_8 = bug_workflow_.BugWorkflow()
    var_9 = lambda *args, **kwargs: -1501
    var_8.matches_choices(value=var_9, choices=None)
    var_13 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_13, start_id=var_13, target_id=var_13
    )
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.read_date_range(date_from=None, date_to=var_13)


@pytest.mark.xfail(strict=True)
def test_235():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_8 = bug_workflow_.BugWorkflow()
    var_9 = lambda *args, **kwargs: -1501
    var_8.matches_choices(value=var_9, choices=None)
    bug_workflow_.BugWorkflow.newest_first(bugs=-2530.36)


def test_236():
    complex


@pytest.mark.xfail(strict=True)
def test_237():
    bug_workflow_.BugWorkflow.newest_first(bugs=None)


@pytest.mark.xfail(strict=True)
def test_238():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_7 = tuple
    var_8 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_7, start_id=var_7, target_id=var_7
    )
    bug_workflow_.BugWorkflow.run_saved_filter(
        user={"Select fields to copy": True},
        name=234,
        saved_filters=var_8,
        bugs=b"\xa2~\x9e",
    )


@pytest.mark.xfail(strict=True)
def test_239():
    bug_workflow_.BugWorkflow.rule_assign(
        bug=True,
        username=(
            "Your role cannot search bugs",
            "US20 - As a project manager, I want a summary report of bugs by\n        severity and status with average resolution time so that I can judge\n        quality trends over a chosen period.:.txt:watchers:watchers",
            "^+'n,`][NiyqeS-",
        ),
        users="",
    )


@pytest.mark.xfail(strict=True)
def test_240():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    var_2 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_3.set_deadline(bug=True, user=var_0, deadline=-1585, reason=var_2)


def test_241():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


def test_242():
    var_4 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = bug_workflow_.BugWorkflow()
    var_7 = lambda *args, **kwargs: -1501
    var_6.matches_choices(value=var_7, choices=None)
    var_11 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_11, start_id=var_11, target_id=var_11
    )
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.read_date_range(
            date_from=var_4, date_to="kv]LVBAg}Td"
        )


def test_243():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    var_13 = bug_workflow_.BugWorkflow()
    var_14 = lambda *args, **kwargs: -1501
    var_13.matches_choices(value=var_14, choices=None)


@pytest.mark.xfail(strict=True)
def test_244():
    var_0 = bug_workflow_.BugWorkflow()
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_5 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_5, start_id=var_5, target_id=var_5
    )
    var_0.matches_keyword(bug=None, keyword="=<<i4G9uMeUu.MirsB,")


def test_245():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


@pytest.mark.xfail(strict=True)
def test_246():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_3.matches_choices(value=var_4, choices=None)
    bug_workflow_.BugWorkflow.matches_keyword(bug=var_1, keyword=var_0)


def test_247():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_4, start_id=var_4, target_id=var_4
    )
    var_11 = bug_workflow_.BugWorkflow()
    var_12 = lambda *args, **kwargs: -1501
    var_11.matches_choices(value=var_12, choices=None)


@pytest.mark.xfail(strict=True)
def test_248():
    bug_workflow_.BugWorkflow.default_deadline(bug=())


@pytest.mark.xfail(strict=True)
def test_249():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )
    bug_workflow_.BugWorkflow.can_be_notified(bug=(), user=var_0, watcher=var_0)


def test_250():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


@pytest.mark.xfail(strict=True)
def test_251():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_5 = bug_workflow_.BugWorkflow()
    var_6 = lambda *args, **kwargs: -1501
    var_5.matches_choices(value=var_6, choices=None)
    bug_workflow_.BugWorkflow.newest_first(bugs=var_5)


@pytest.mark.xfail(strict=True)
def test_252():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = lambda *args, **kwargs: []
    bug_workflow_.BugWorkflow.matches_dates(bug=var_1, start=[], end=var_1)


def test_253():
    bug_workflow_.BugWorkflow()


@pytest.mark.xfail(strict=True)
def test_254():
    var_5 = bug_workflow_.BugWorkflow()
    var_6 = lambda *args, **kwargs: -1501
    var_5.matches_choices(value=var_6, choices=None)
    var_9 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_9, start_id=var_9, target_id=var_9
    )
    var_17 = lambda *args, **kwargs: -1501
    var_19 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.wants_notification(
        bug=var_19, event=[-535.95, 1], settings=var_17
    )


def test_255():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_256():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = bug_workflow_.BugWorkflow()
    var_7 = lambda *args, **kwargs: -1501
    var_6.matches_choices(value=var_7, choices=None)
    var_17 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_17, start_id=var_17, target_id=var_17
    )


@pytest.mark.xfail(strict=True)
def test_257():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_10 = bug_workflow_.BugWorkflow()
    var_11 = lambda *args, **kwargs: -1501
    var_12 = var_10.matches_choices(value=var_11, choices=None)
    var_13 = bug_workflow_.BugWorkflow()
    var_13.matches_choices(value=var_12, choices=var_11)


def test_258():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_8 = bug_workflow_.BugWorkflow()
    var_9 = lambda *args, **kwargs: -1501
    var_8.matches_choices(value=var_9, choices=None)


def test_259():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_3.matches_choices(value=var_4, choices=None)
    var_6 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_6, start_id=var_6, target_id=var_6
    )


def test_260():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_13 = bug_workflow_.BugWorkflow()
    var_14 = lambda *args, **kwargs: -1501
    var_13.matches_choices(value=var_14, choices=None)


@pytest.mark.xfail(strict=True)
def test_261():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.manage_notifications(
        bug=complex(-166.525388, -645.0),
        user=var_1,
        event={True, "Only rename accepts a new versionwBUG-13", "description"},
        preferences={"withdraw": -1551.47},
        users=b"c\xfda\xc2\x1ci\x8fDJ\xc4\x07\x0e\x9b\\\n2\xf9",
    )


@pytest.mark.xfail(strict=True)
def test_262():
    var_0 = bug_workflow_.BugWorkflow()
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_11 = bug_workflow_.BugWorkflow()
    var_12 = lambda *args, **kwargs: -1501
    var_13 = var_11.matches_choices(value=var_12, choices=None)
    var_14 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_14, start_id=var_14, target_id=var_14
    )
    var_11.set_deadline(bug=var_13, user=False, deadline=set(), reason=var_0)


@pytest.mark.xfail(strict=True)
def test_263():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_7 = bug_workflow_.BugWorkflow()
    var_8 = lambda *args, **kwargs: -1501
    var_7.matches_choices(value=var_8, choices=None)
    var_3.matches_keyword(bug=True, keyword=var_7)


@pytest.mark.xfail(strict=True)
def test_264():
    bug_workflow_.BugWorkflow.can_see_bug(bug=None, user=0)


@pytest.mark.xfail(strict=True)
def test_265():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_12 = bug_workflow_.BugWorkflow()
    var_13 = lambda *args, **kwargs: -1501
    var_14 = var_12.matches_choices(value=var_13, choices=None)
    var_15 = bug_workflow_.BugWorkflow()
    var_15.rule_notify(bug=False, target=var_14, event=var_12, users=var_13)


@pytest.mark.xfail(strict=True)
def test_266():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_12 = bug_workflow_.BugWorkflow()
    var_13 = lambda *args, **kwargs: -1501
    var_12.matches_choices(value=var_13, choices=None)
    bug_workflow_.BugWorkflow.can_be_notified(
        bug=True, user=complex(-320.9, 2985.85408), watcher=506.18
    )


@pytest.mark.xfail(strict=True)
def test_267():
    var_0 = bug_workflow_.BugWorkflow()
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_4.matches_choices(value=var_5, choices=None)
    var_7 = bug_workflow_.BugWorkflow()
    bug_workflow_.BugWorkflow.set_deadline(
        bug=var_7, user=var_0, deadline=var_5, reason=var_5
    )


@pytest.mark.xfail(strict=True)
def test_268():
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_4.matches_choices(value=var_5, choices=None)
    var_8 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_8, start_id=var_8, target_id=var_8
    )
    var_18 = bug_workflow_.BugWorkflow.next_bug_id(bugs="%1R*~YA@?|oC")
    bug_workflow_.BugWorkflow.conditions_met(
        bug={"Project not found": False}, conditions=var_18
    )


@pytest.mark.xfail(strict=True)
def test_269():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.link_bugs(
        bugs=var_1,
        user={-1351.03, False, -1277},
        bug_id=var_0,
        other_id=complex(1449.747, 1426.0),
        link_type=var_1,
    )


@pytest.mark.xfail(strict=True)
def test_270():
    var_0 = tuple
    var_1 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    var_5 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = bug_workflow_.BugWorkflow.next_bug_id(bugs=var_5)
    var_7 = bug_workflow_.BugWorkflow()
    var_8 = lambda *args, **kwargs: -1501
    var_7.matches_choices(value=var_8, choices=None)
    var_11 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_7.generate_summary_report(
        bugs=var_6, user=var_0, date_to=var_11, group_by=var_1
    )


@pytest.mark.xfail(strict=True)
def test_271():
    var_0 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_1 = bug_workflow_.BugWorkflow.next_bug_id(bugs=var_0)
    var_2 = object
    bug_workflow_.BugWorkflow.search_bugs(
        bugs="JJaXe4[0Og(jvG)SE!{", user=var_1, status=var_2, date_to=var_1
    )


def test_272():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_3.matches_choices(value=var_4, choices=None)
    var_6 = bug_workflow_.BugWorkflow()
    var_15 = tuple
    var_16 = bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_15, start_id=var_15, target_id=var_15
    )
    with pytest.raises(ValueError):
        var_3.manage_notifications(
            bug=None,
            user=965.69,
            event=("RlNB9\rct8<nD!i8d~", 1692),
            preferences=var_16,
            users=var_6,
        )


@pytest.mark.xfail(strict=True)
def test_273():
    bug_workflow_.BugWorkflow.newest_first(bugs=True)


def test_274():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_4.matches_choices(value=var_5, choices=None)
    var_8 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_8, start_id=var_8, target_id=var_8
    )


@pytest.mark.xfail(strict=True)
def test_275():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = bug_workflow_.BugWorkflow()
    var_7 = lambda *args, **kwargs: -1501
    var_6.matches_choices(value=var_7, choices=None)
    var_9 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_9, start_id=var_9, target_id=var_9
    )
    var_16 = tuple
    bug_workflow_.BugWorkflow.save_search_filter(
        saved_filters=var_16,
        user=complex(-2269.6, -2058.67),
        name=False,
        filters="BUG-13\nBugs must be a list",
    )


def test_276():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = bug_workflow_.BugWorkflow()
    var_7 = lambda *args, **kwargs: -1501
    var_6.matches_choices(value=var_7, choices=None)
    var_10 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_10, start_id=var_10, target_id=var_10
    )


def test_277():
    var_1 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_1, start_id=var_1, target_id=var_1
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_9 = bug_workflow_.BugWorkflow()
    var_10 = lambda *args, **kwargs: -1501
    var_9.matches_choices(value=var_10, choices=None)


def test_278():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_4.matches_choices(value=var_5, choices=None)
    var_8 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_8, start_id=var_8, target_id=var_8
    )


def test_279():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_5 = bug_workflow_.BugWorkflow()
    var_6 = lambda *args, **kwargs: -1501
    var_5.matches_choices(value=var_6, choices=None)
    var_15 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_15, start_id=var_15, target_id=var_15
    )


def test_280():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_4.matches_choices(value=var_5, choices=None)
    var_14 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_14, start_id=var_14, target_id=var_14
    )


@pytest.mark.xfail(strict=True)
def test_281():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_4, start_id=var_4, target_id=var_4
    )
    bug_workflow_.BugWorkflow.generate_summary_report(
        bugs=None, user=b"9d\xd4\xc54\x99\x96\xbe\x12'\x0e\x14\xe9"
    )


def test_282():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )


def test_283():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_2 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_2, start_id=var_2, target_id=var_2
    )
    var_10 = bug_workflow_.BugWorkflow()
    var_11 = lambda *args, **kwargs: -1501
    var_10.matches_choices(value=var_11, choices=None)
    var_17 = bug_workflow_.BugWorkflow
    bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "New password must be at least 8 characters": 2866,
            "Created date": 1483.35,
            "Marked as the original of ": 2113.94,
        },
        username=var_17,
    )


@pytest.mark.xfail(strict=True)
def test_284():
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_4.matches_choices(value=var_5, choices=None)
    var_18 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_18, start_id=var_18, target_id=var_18
    )
    var_25 = bug_workflow_.BugWorkflow()
    var_26 = bug_workflow_.BugWorkflow.next_bug_id(bugs="%1R*~YA@?|oC")
    var_25.blocks_chain_reaches(
        bugs=var_26, start_id=complex(2508.8224, -2485.0377552), target_id=var_18
    )


@pytest.mark.xfail(strict=True)
def test_285():
    bug_workflow_.BugWorkflow.matches_keyword(bug=[-1088, 2613.32, 764], keyword=698.7)


@pytest.mark.xfail(strict=True)
def test_286():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_5 = bug_workflow_.BugWorkflow
    bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "New password must be at least 8 characters": 2866,
            "Created date": 1483.35,
            "Marked as the original of ": 2113.94,
        },
        username=var_5,
    )
    var_10 = bug_workflow_.BugWorkflow()
    var_11 = lambda *args, **kwargs: -1501
    var_10.matches_choices(value=var_11, choices=None)
    var_13 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_13, start_id=var_13, target_id=var_13
    )
    bug_workflow_.BugWorkflow.newest_first(bugs=b"\x82\xa0\xfa\xccpgaV")


def test_287():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])


def test_288():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    var_2 = bug_workflow_.BugWorkflow
    bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "New password must be at least 8 characters": 2866,
            "Created date": 1483.35,
            "Marked as the original of ": 2113.94,
        },
        username=var_2,
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_7 = bug_workflow_.BugWorkflow()
    var_7.blocks_chain_reaches(bugs=(), start_id=var_0, target_id=None)


def test_289():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow()
    var_4 = lambda *args, **kwargs: -1501
    var_3.matches_choices(value=var_4, choices=None)
    var_7 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_7, start_id=var_7, target_id=var_7
    )


def test_290():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_4.matches_choices(value=var_5, choices=None)
    var_10 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_10, start_id=var_10, target_id=var_10
    )
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_filters(
            user=complex(-1717.676995, -260.0), filters=()
        )


def test_291():
    var_0 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_0, start_id=var_0, target_id=var_0
    )
    var_2 = bug_workflow_.BugWorkflow
    bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "New password must be at least 8 characters": 2866,
            "Created date": 1483.35,
            "Marked as the original of ": 2113.94,
        },
        username=var_2,
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_8 = tuple
    var_15 = bug_workflow_.BugWorkflow()
    var_16 = lambda *args, **kwargs: -1501
    var_15.matches_choices(value=var_16, choices=None)
    with pytest.raises(ValueError):
        bug_workflow_.BugWorkflow.check_filters(user=b"\xe5L\x94\x19Vj", filters=var_8)


def test_292():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_4.matches_choices(value=var_5, choices=None)


def test_293():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_3, start_id=var_3, target_id=var_3
    )


@pytest.mark.xfail(strict=True)
def test_294():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_4 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_4, start_id=var_4, target_id=var_4
    )
    var_14 = bug_workflow_.BugWorkflow()
    var_15 = lambda *args, **kwargs: -1501
    var_14.matches_choices(value=var_15, choices=None)
    var_27 = bug_workflow_.BugWorkflow
    bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "New password must be at least 8 characters": 2866,
            "Created date": 1483.35,
            "Marked as the original of ": 2113.94,
        },
        username=var_27,
    )
    bug_workflow_.BugWorkflow.is_blank(text=(False,))


def test_295():
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_6, start_id=var_6, target_id=var_6
    )
    var_16 = bug_workflow_.BugWorkflow()
    var_17 = lambda *args, **kwargs: -1501
    var_16.matches_choices(value=var_17, choices=None)
    var_19 = bug_workflow_.BugWorkflow
    var_20 = bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "New password must be at least 8 characters": 2866,
            "Created date": 1483.35,
            "Marked as the original of ": 2113.94,
        },
        username=var_19,
    )
    with pytest.raises(ValueError):
        var_16.check_action(action=var_20)


@pytest.mark.xfail(strict=True)
def test_296():
    var_0 = bug_workflow_.BugWorkflow()
    var_1 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_3 = bug_workflow_.BugWorkflow
    bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "New password must be at least 8 characters": 2866,
            "Created date": 1483.35,
            "Marked as the original of ": 2113.94,
        },
        username=var_3,
    )
    var_9 = tuple
    bug_workflow_.BugWorkflow.blocks_chain_reaches(
        bugs=var_9, start_id=var_9, target_id=var_9
    )
    var_0.transition_status(
        bug=var_9, user=(), new_status={True, True, False}, resolution=var_1
    )


@pytest.mark.xfail(strict=True)
def test_297():
    var_4 = bug_workflow_.BugWorkflow()
    var_5 = lambda *args, **kwargs: -1501
    var_4.matches_choices(value=var_5, choices=None)
    var_9 = bug_workflow_.BugWorkflow()
    var_11 = bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_12 = bug_workflow_.BugWorkflow.next_bug_id(bugs=var_11)
    var_13 = bug_workflow_.BugWorkflow
    bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "New password must be at least 8 characters": 2866,
            "Created date": 1483.35,
            "Marked as the original of ": 2113.94,
        },
        username=var_13,
    )
    var_9.manage_notifications(
        bug=var_4, user=var_12, event=var_13, preferences={-119.77}, users=None
    )


@pytest.mark.xfail(strict=True)
def test_298():
    var_0 = bug_workflow_.BugWorkflow
    bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "New password must be at least 8 characters": 2866,
            "Created date": 1483.35,
            "Marked as the original of ": 2113.94,
        },
        username=var_0,
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    bug_workflow_.BugWorkflow.matches_keyword(
        bug=var_0, keyword=complex(-2000.7003, -4464.5)
    )


def test_299():
    var_0 = bug_workflow_.BugWorkflow
    bug_workflow_.BugWorkflow.read_preferences(
        preferences={
            "New password must be at least 8 characters": 2866,
            "Created date": 1483.35,
            "Marked as the original of ": 2113.94,
        },
        username=var_0,
    )
    bug_workflow_.BugWorkflow.next_bug_id(bugs=[])
    var_6 = bug_workflow_.BugWorkflow()
    var_7 = lambda *args, **kwargs: -1501
    var_6.matches_choices(value=var_7, choices=None)
