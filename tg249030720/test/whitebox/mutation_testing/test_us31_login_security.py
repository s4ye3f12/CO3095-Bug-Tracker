#  This file was automatically generated using Pynguin.
# US31 - Log in securely
# White-box technique: Mutation Testing

import pytest
import sys
import source.login_security

login_security_ = sys.modules["source.login_security"]


def test_0():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )


def test_1():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"


def test_2():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()


def test_3():
    var_0 = login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_0.change_password(
        users=var_0,
        acting_user=set(),
        target_username=(),
        current_password=None,
        new_password=var_0,
        confirm_password=(-3210.75,),
    )


def test_4():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_2 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_5 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_2,
        target_username=var_5,
        current_password=var_0,
        new_password=var_1,
        confirm_password=None,
    )


def test_5():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_1,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()


def test_6():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_1,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_5 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_5,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    var_9 = repr
    var_10 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_9,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_11 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_14 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_11,
        target_username=var_14,
        current_password=var_9,
        new_password=var_10,
        confirm_password=None,
    )
    login_security_.LoginSecurity()
    var_17 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_17,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()


def test_7():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    var_2 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()


def test_8():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_1,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_6 = repr
    var_7 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_6,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_8 = login_security_.LoginSecurity()
    var_9 = login_security_.LoginSecurity()
    var_10 = var_9.change_password(
        users=var_9,
        acting_user=set(),
        target_username=(),
        current_password=None,
        new_password=var_9,
        confirm_password=(-3210.75,),
    )
    var_11 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_8,
        target_username=var_11,
        current_password=var_6,
        new_password=var_7,
        confirm_password=None,
    )
    login_security_.LoginSecurity.change_password(
        users=var_1,
        acting_user={},
        target_username=var_11,
        current_password=var_8,
        new_password=var_1,
        confirm_password=var_10,
    )


def test_9():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()


def test_10():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_1,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_6 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_6,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_10 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_10,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()


def test_11():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    var_3 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_3,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_5 = repr
    var_6 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_5,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_7 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_10 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_7,
        target_username=var_10,
        current_password=var_5,
        new_password=var_6,
        confirm_password=None,
    )
    var_12 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_12,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    var_16 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_16,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_22 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_22,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_29 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_29,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()


def test_12():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    var_2 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_8 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_8,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_10 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_10,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_17 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_17,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_19 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_22 = repr
    var_23 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_22,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_24 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_27 = bool
    var_28 = login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_24,
        target_username=var_27,
        current_password=var_22,
        new_password=var_23,
        confirm_password=None,
    )
    login_security_.LoginSecurity.change_password(
        users=3,
        acting_user=var_27,
        target_username=var_28,
        current_password=var_10,
        new_password=var_19,
        confirm_password=var_17,
    )


def test_13():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    var_2 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_8 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_8,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()


def test_14():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = login_security_.LoginSecurity()
    var_2 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_12 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_12,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_17 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_17,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    var_21 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_21,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_23 = repr
    var_24 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_23,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_25 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_28 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_25,
        target_username=var_28,
        current_password=var_23,
        new_password=var_24,
        confirm_password=None,
    )
    login_security_.LoginSecurity.change_password(
        users=set(),
        acting_user=True,
        target_username=var_1,
        current_password=b"H\xdf\xc1\xac\xe82\x98\x15\t\x12\xcaC",
        new_password={
            "US40 - As a team member, I want to type short commands so that\n        I can use the system quickly without menus.": -224.83
        },
        confirm_password="BUL+=hkf",
    )


def test_15():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_2 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_4 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_4,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_9 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_9,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()


def test_16():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_2 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_6 = repr
    var_7 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_6,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_8 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_11 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_8,
        target_username=var_11,
        current_password=var_6,
        new_password=var_7,
        confirm_password=None,
    )
    login_security_.LoginSecurity()
    var_14 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_14,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    var_17 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.change_password(
        users=var_6,
        acting_user=var_6,
        target_username=[],
        current_password={
            -1236,
            -2060,
            "In Progress US37 - As a team member, I want to tag bugs so that I can group\n        them in my own way.",
        },
        new_password=var_17,
        confirm_password=var_14,
    )


def test_17():
    login_security_.LoginSecurity.change_password(
        users={False},
        acting_user=False,
        target_username=True,
        current_password=[],
        new_password=None,
        confirm_password=-3336.59,
    )
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"


def test_18():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_2 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_6 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_6,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_12 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_12,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_19 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_19,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_24 = repr
    var_25 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_24,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_26 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_29 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_26,
        target_username=var_29,
        current_password=var_24,
        new_password=var_25,
        confirm_password=None,
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.change_password(
        users={False},
        acting_user=False,
        target_username=True,
        current_password=[],
        new_password=None,
        confirm_password=-3336.59,
    )
    login_security_.LoginSecurity()


def test_19():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_3 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_3,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_9 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_9,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_15 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_15,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_19 = repr
    var_20 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_19,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_21 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_24 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_21,
        target_username=var_24,
        current_password=var_19,
        new_password=var_20,
        confirm_password=None,
    )
    var_26 = login_security_.LoginSecurity.change_password(
        users={False},
        acting_user=False,
        target_username=True,
        current_password=[],
        new_password=None,
        confirm_password=-3336.59,
    )
    var_27 = repr
    var_28 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_27,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    var_30 = repr
    var_31 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_30,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.change_password(
        users=(732,),
        acting_user=var_31,
        target_username=var_15,
        current_password=var_26,
        new_password=var_28,
        confirm_password=b"p\xec\x10\xedm\xa2",
    )


@pytest.mark.xfail(strict=True)
def test_20():
    var_0 = object
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.login(
        users={"project manager": 4924, "admin": True}, username=var_0, password=var_0
    )


@pytest.mark.xfail(strict=True)
def test_21():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity.hash_password(password=var_0)


@pytest.mark.xfail(strict=True)
def test_22():
    var_0 = lambda *args, **kwargs: "tester"
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.login(users=var_0, username=var_0, password=var_0)


@pytest.mark.xfail(strict=True)
def test_23():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_5 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_5,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_10 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_10,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_12 = repr
    var_13 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_12,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_14 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_17 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_14,
        target_username=var_17,
        current_password=var_12,
        new_password=var_13,
        confirm_password=None,
    )
    login_security_.LoginSecurity.hash_password(password=var_17)


@pytest.mark.xfail(strict=True)
def test_24():
    login_security_.LoginSecurity.hash_password(password=-1449)


@pytest.mark.xfail(strict=True)
def test_25():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_2 = repr
    var_3 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_4 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_7 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_4,
        target_username=var_7,
        current_password=var_2,
        new_password=var_3,
        confirm_password=None,
    )
    login_security_.LoginSecurity()
    var_10 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_10,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_14 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_14,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity.hash_password(password=var_2)


@pytest.mark.xfail(strict=True)
def test_26():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_4 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_4,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_9 = login_security_.LoginSecurity()
    var_10 = repr
    var_11 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_10,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_12 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_15 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_12,
        target_username=var_15,
        current_password=var_10,
        new_password=var_11,
        confirm_password=None,
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_20 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_20,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_9.hash_password(password=var_1)


@pytest.mark.xfail(strict=True)
def test_27():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.hash_password(password=var_0)


@pytest.mark.xfail(strict=True)
def test_28():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_2 = login_security_.LoginSecurity()
    var_2.hash_password(password=b"N(`\xe5%\xf2 \xcd9P\x82><\xc1/J_k\xa9")


@pytest.mark.xfail(strict=True)
def test_29():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    var_2 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    var_5 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_7 = login_security_.LoginSecurity()
    var_8 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_8,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_7.login(users=var_5, username=var_7, password=var_2)


@pytest.mark.xfail(strict=True)
def test_30():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_5 = repr
    var_6 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_5,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_7 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_10 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_7,
        target_username=var_10,
        current_password=var_5,
        new_password=var_6,
        confirm_password=None,
    )
    var_12 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_12,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_17 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_17,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.login(
        users=var_12,
        username=var_0,
        password=b"\x01\\\n\x1d\x9e\x00\xffE\xdf\xa3\xb3J\xba",
    )


@pytest.mark.xfail(strict=True)
def test_31():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_2 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_5 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_2,
        target_username=var_5,
        current_password=var_0,
        new_password=var_1,
        confirm_password=None,
    )
    var_7 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_7,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_9 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_9,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_11 = login_security_.LoginSecurity()
    var_12 = var_11.change_password(
        users={},
        acting_user=False,
        target_username=[3558.18, 1, 2094],
        current_password=-2675,
        new_password=[False],
        confirm_password=(-41,),
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_15 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_15,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_17 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_17.login(users=var_12, username=var_7, password=var_2)


@pytest.mark.xfail(strict=True)
def test_32():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.login(users={}, username=var_0, password={})


@pytest.mark.xfail(strict=True)
def test_33():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    var_2 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_8 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_8,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_10 = repr
    var_11 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_10,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_12 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_15 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_12,
        target_username=var_15,
        current_password=var_10,
        new_password=var_11,
        confirm_password=None,
    )
    var_17 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_17,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.hash_password(password=var_8)


def test_34():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    var_3 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_3,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_7 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_7,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_9 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_9,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    var_13 = repr
    var_14 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_13,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_15 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_18 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_15,
        target_username=var_18,
        current_password=var_13,
        new_password=var_14,
        confirm_password=None,
    )


def test_35():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    var_3 = repr
    var_4 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_3,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_5 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_8 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_5,
        target_username=var_8,
        current_password=var_3,
        new_password=var_4,
        confirm_password=None,
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_12 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_12,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    with pytest.raises(ValueError):
        login_security_.LoginSecurity.login(users=var_8, username=var_1, password=-787)


@pytest.mark.xfail(strict=True)
def test_36():
    login_security_.LoginSecurity.change_password(
        users={False},
        acting_user=False,
        target_username=True,
        current_password=[],
        new_password=None,
        confirm_password=-3336.59,
    )
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    var_2 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    var_5 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_5.hash_password(password=3)


def test_37():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_0,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_2 = repr
    var_3 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_4 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    with pytest.raises(ValueError):
        var_4.login(users=var_4, username=var_3, password=var_4)


@pytest.mark.xfail(strict=True)
def test_38():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = login_security_.LoginSecurity()
    var_2 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_2,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_9 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_9,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_14 = repr
    var_15 = login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_14,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    var_16 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_19 = bool
    login_security_.LoginSecurity.change_password(
        users=True,
        acting_user=var_16,
        target_username=var_19,
        current_password=var_14,
        new_password=var_15,
        confirm_password=None,
    )
    var_21 = repr
    login_security_.LoginSecurity.change_password(
        users=b"8=\xcd\xf7$\xcd\x8br\x17\x14\xfeQ\xe0\x82\xff\xee}\x1bM",
        acting_user=b"4\xf6\xcc\x9a\x8c\x96Iq\x17\x98\xccbQ\x93=J/0",
        target_username=None,
        current_password=b"\xe0&\xec\t\xd7",
        new_password=var_21,
        confirm_password={
            "Too many failed attempts, account locked": True,
            "Please enter a username and password": 3,
            "US31 - As a team member, I want to log in securely so that only\n        authorised people can access bug records.": "{sL",
        },
    )
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_1.hash_password(password=var_19)


@pytest.mark.xfail(strict=True)
def test_39():
    login_security_.LoginSecurity.login(
        users=complex(1130.55778, -498.9),
        username=595,
        password=complex(151.84, -1635.71),
    )
